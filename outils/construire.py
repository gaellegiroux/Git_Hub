#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Construit le guide aux formats HTML et Word à partir du fichier Markdown.

Usage :
    python outils/construire.py

Dépendances :
    pip install markdown python-docx

Le script :
  1. relit GUIDE_GIT_GITHUB.md ;
  2. régénère le sommaire cliquable entre les marqueurs <!-- TOC --> ;
  3. produit index.html (version portfolio, imprimable en PDF) ;
  4. produit Guide_Git_GitHub_Debutant.docx (version Word).

Le PDF est ensuite exporté depuis Word (voir outils/exporter_pdf.ps1).
"""

from __future__ import annotations

import html
import re
import unicodedata
from pathlib import Path

import markdown
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

RACINE = Path(__file__).resolve().parent.parent
SOURCE = RACINE / "GUIDE_GIT_GITHUB.md"
SORTIE_HTML = RACINE / "index.html"
SORTIE_DOCX = RACINE / "Guide_Git_GitHub_Debutant.docx"

BLEU_FONCE = RGBColor(0x1F, 0x38, 0x64)
BLEU = RGBColor(0x2E, 0x74, 0xB5)
GRIS = RGBColor(0x59, 0x59, 0x59)
GRIS_CLAIR = RGBColor(0x7F, 0x7F, 0x7F)
ORANGE = RGBColor(0xF0, 0x50, 0x32)
VERT = RGBColor(0x1E, 0x7D, 0x3C)


# ---------------------------------------------------------------------------
# Utilitaires communs
# ---------------------------------------------------------------------------

def lire_source() -> tuple[dict, str]:
    """Sépare l'entête (front matter HTML) du corps Markdown."""
    texte = SOURCE.read_text(encoding="utf-8")
    meta: dict[str, str] = {}
    m = re.match(r"\A<!--(.*?)-->\s*", texte, re.S)
    if m:
        for ligne in m.group(1).splitlines():
            if ":" in ligne:
                cle, valeur = ligne.split(":", 1)
                meta[cle.strip()] = valeur.strip()
        texte = texte[m.end():]
    return meta, texte.strip()


def slugifier(titre: str, separateur: str = "-") -> str:
    """Reproduit fidèlement le comportement des ancres GitHub."""
    t = titre.strip().lower()
    t = re.sub(r"[^\w\- ]", "", t, flags=re.UNICODE)
    return t.replace(" ", separateur)


def sans_balises(texte: str) -> str:
    """Supprime le formatage Markdown d'un titre pour fabriquer une ancre."""
    texte = re.sub(r"`([^`]*)`", r"\1", texte)
    texte = re.sub(r"\*\*([^*]*)\*\*", r"\1", texte)
    texte = re.sub(r"\*([^*]*)\*", r"\1", texte)
    texte = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", texte)
    return texte


# ---------------------------------------------------------------------------
# Analyse du Markdown en blocs
# ---------------------------------------------------------------------------

def analyser(texte: str) -> list[dict]:
    """Découpe le Markdown en blocs simples (titres, paragraphes, listes...)."""
    lignes = texte.splitlines()
    blocs: list[dict] = []
    i = 0
    while i < len(lignes):
        ligne = lignes[i]
        dépouillée = ligne.strip()

        # Ligne vide
        if not dépouillée:
            i += 1
            continue

        # Sommaire Markdown : ignorer tout le bloc (le Word a son propre sommaire)
        if "<!-- TOC -->" in dépouillée:
            while i < len(lignes) and "<!-- /TOC -->" not in lignes[i]:
                i += 1
            i += 1
            continue

        # Commentaire HTML (hors front matter)
        if dépouillée.startswith("<!--"):
            while i < len(lignes) and "-->" not in lignes[i]:
                i += 1
            i += 1
            continue

        # Titre
        m = re.match(r"^(#{1,6})\s+(.*)$", ligne)
        if m:
            blocs.append({"type": "titre", "niveau": len(m.group(1)), "texte": m.group(2).strip()})
            i += 1
            continue

        # Séparateur horizontal
        if re.match(r"^(\*{3,}|-{3,}|_{3,})\s*$", dépouillée):
            blocs.append({"type": "hr"})
            i += 1
            continue

        # Bloc de code (backticks ou tildes, longueur variable)
        m = re.match(r"^(`{3,}|~{3,})\s*([\w+-]*)", dépouillée)
        if m:
            fence = m.group(1)
            langage = m.group(2) or "text"
            i += 1
            contenu: list[str] = []
            while i < len(lignes):
                if re.match(r"^\s*" + re.escape(fence[0]) + "{" + str(len(fence)) + r",}\s*$", lignes[i]):
                    i += 1
                    break
                contenu.append(lignes[i])
                i += 1
            blocs.append({"type": "code", "langage": langage, "lignes": contenu})
            continue

        # Tableau
        if dépouillée.startswith("|") and i + 1 < len(lignes) and re.match(
            r"^\s*\|[\s:|-]+\|\s*$", lignes[i + 1]
        ):
            entetes = [c.strip() for c in dépouillée.strip("|").split("|")]
            i += 2
            rangées: list[list[str]] = []
            while i < len(lignes) and lignes[i].strip().startswith("|"):
                rangées.append([c.strip() for c in lignes[i].strip().strip("|").split("|")])
                i += 1
            blocs.append({"type": "tableau", "entetes": entetes, "rangees": rangées})
            continue

        # Citation / encadré
        if dépouillée.startswith(">"):
            paragraphes: list[str] = []
            courant: list[str] = []
            while i < len(lignes) and lignes[i].strip().startswith(">"):
                contenu = lignes[i].strip()[1:].strip()
                if contenu:
                    courant.append(contenu)
                elif courant:
                    paragraphes.append(" ".join(courant))
                    courant = []
                i += 1
            if courant:
                paragraphes.append(" ".join(courant))
            blocs.append({"type": "citation", "paragraphes": paragraphes})
            continue

        # Liste à puces / numérotée / cases à cocher
        m = re.match(r"^(\s*)([-*+]|\d+\.)\s+(.*)$", ligne)
        if m:
            ordonnee = m.group(2)[0].isdigit()
            éléments = []
            while i < len(lignes):
                m2 = re.match(r"^(\s*)([-*+]|\d+\.)\s+(.*)$", lignes[i])
                if not m2:
                    break
                éléments.append(m2.group(3).strip())
                i += 1
            blocs.append({"type": "liste", "ordonnee": ordonnee, "elements": éléments})
            continue

        # Image seule (badges, illustrations)
        if re.match(r"^!\[[^\]]*\]\([^)]*\)(\s*!\[[^\]]*\]\([^)]*\))*\s*$", dépouillée):
            blocs.append({"type": "image", "texte": dépouillée})
            i += 1
            continue

        # Paragraphe : on regroupe les lignes jusqu'à une ligne vide ou spéciale
        morceaux = [dépouillée]
        i += 1
        while i < len(lignes):
            suivant = lignes[i]
            s = suivant.strip()
            if not s or s.startswith(("#", "```", "~~~", "|", ">", "<!--")):
                break
            if re.match(r"^(\s*)([-*+]|\d+\.)\s+", suivant) or re.match(r"^(\*{3,}|-{3,}|_{3,})\s*$", s):
                break
            morceaux.append(s)
            i += 1
        blocs.append({"type": "paragraphe", "texte": " ".join(morceaux)})

    return blocs


def bloc_est_image_seule(texte: str) -> bool:
    return bool(re.match(r"^!\[[^\]]*\]\([^)]*\)(\s*!\[[^\]]*\]\([^)]*\))*\s*$", texte))


# ---------------------------------------------------------------------------
# Sommaire Markdown
# ---------------------------------------------------------------------------

def construire_sommaire(texte: str) -> str:
    """Génère un sommaire cliquable, avec ancres identiques à GitHub."""
    blocs = analyser(texte)
    vus: dict[str, int] = {}
    lignes: list[str] = []
    for bloc in blocs:
        if bloc["type"] != "titre" or bloc["niveau"] not in (2, 3):
            continue
        titre = sans_balises(bloc["texte"])
        if titre.strip().lower() == "sommaire":
            continue
        ancre = slugifier(titre)
        if ancre in vus:
            vus[ancre] += 1
            ancre = f"{ancre}-{vus[ancre]}"
        else:
            vus[ancre] = 0
        retrait = "" if bloc["niveau"] == 2 else "  "
        lignes.append(f"{retrait}- [{titre}](#{ancre})")
    return "\n".join(lignes)


def mettre_a_jour_markdown() -> str:
    texte = SOURCE.read_text(encoding="utf-8")
    sommaire = construire_sommaire(texte)
    nouveau = re.sub(
        r"(<!-- TOC -->)(.*?)(<!-- /TOC -->)",
        lambda m: f"{m.group(1)}\n{sommaire}\n{m.group(3)}",
        texte,
        flags=re.S,
    )
    SOURCE.write_text(nouveau, encoding="utf-8")
    return nouveau


# ---------------------------------------------------------------------------
# Word
# ---------------------------------------------------------------------------

INLINE = re.compile(r"(\*\*.+?\*\*|\*[^*\n]+?\*|`[^`]+`|\[[^\]]+\]\([^)]+\))")


def ombre(paragraphe, couleur: str) -> None:
    pPr = paragraphe._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), couleur)
    # Respecter l'ordre imposé par le schéma OOXML (Word refuse sinon)
    pPr.insert_element_before(
        shd,
        "w:tabs", "w:suppressAutoHyphens", "w:kinsoku", "w:wordWrap",
        "w:overflowPunct", "w:topLinePunct", "w:autoSpaceDE", "w:autoSpaceDN",
        "w:bidi", "w:adjustRightInd", "w:snapToGrid", "w:spacing", "w:ind",
        "w:contextualSpacing", "w:mirrorIndents", "w:suppressOverlap", "w:jc",
        "w:textDirection", "w:textAlignment", "w:textboxTightWrap",
        "w:outlineLvl", "w:divId", "w:cnfStyle", "w:rPr", "w:sectPr",
        "w:pPrChange",
    )


def bordure(paragraphe, côté: str = "bottom", couleur: str = "2E74B5", taille: int = 8) -> None:
    pPr = paragraphe._p.get_or_add_pPr()
    pBdr = pPr.find(qn("w:pBdr"))
    if pBdr is None:
        pBdr = OxmlElement("w:pBdr")
        pPr.insert_element_before(
            pBdr,
            "w:shd", "w:tabs", "w:suppressAutoHyphens", "w:kinsoku", "w:wordWrap",
            "w:overflowPunct", "w:topLinePunct", "w:autoSpaceDE", "w:autoSpaceDN",
            "w:bidi", "w:adjustRightInd", "w:snapToGrid", "w:spacing", "w:ind",
            "w:contextualSpacing", "w:mirrorIndents", "w:suppressOverlap", "w:jc",
            "w:textDirection", "w:textAlignment", "w:textboxTightWrap",
            "w:outlineLvl", "w:divId", "w:cnfStyle", "w:rPr", "w:sectPr",
            "w:pPrChange",
        )
    el = OxmlElement(f"w:{côté}")
    el.set(qn("w:val"), "single")
    el.set(qn("w:sz"), str(taille))
    el.set(qn("w:space"), "4")
    el.set(qn("w:color"), couleur)
    pBdr.append(el)


def champ(paragraphe, instruction: str, provisoire: str = "") -> None:
    run = paragraphe.add_run()
    debut = OxmlElement("w:fldChar")
    debut.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = instruction
    sep = OxmlElement("w:fldChar")
    sep.set(qn("w:fldCharType"), "separate")
    texte = OxmlElement("w:t")
    texte.text = provisoire
    fin = OxmlElement("w:fldChar")
    fin.set(qn("w:fldCharType"), "end")
    for el in (debut, instr, sep, texte, fin):
        run._r.append(el)


def lien(paragraphe, texte: str, url: str, taille=None, couleur=BLEU) -> None:
    part = paragraphe.part
    r_id = part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )
    hyperlien = OxmlElement("w:hyperlink")
    hyperlien.set(qn("r:id"), r_id)
    nouveau_run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    couleur_el = OxmlElement("w:color")
    couleur_el.set(qn("w:val"), str(couleur))
    rPr.append(couleur_el)
    soulignement = OxmlElement("w:u")
    soulignement.set(qn("w:val"), "single")
    rPr.append(soulignement)
    if taille:
        sz = OxmlElement("w:sz")
        sz.set(qn("w:val"), str(int(taille * 2)))
        rPr.append(sz)
    nouveau_run.append(rPr)
    t = OxmlElement("w:t")
    t.set(qn("xml:space"), "preserve")
    t.text = texte
    nouveau_run.append(t)
    hyperlien.append(nouveau_run)
    paragraphe._p.append(hyperlien)


def ecrire_inline(paragraphe, texte: str, taille=None, couleur=None, gras=False, italique=False) -> None:
    """Écrit du texte en respectant **gras**, *italique*, `code` et [liens](url)."""
    for morceau in INLINE.split(texte):
        if not morceau:
            continue
        if morceau.startswith("**") and morceau.endswith("**") and len(morceau) > 4:
            run = paragraphe.add_run(morceau[2:-2])
            run.bold = True
        elif morceau.startswith("*") and morceau.endswith("*") and len(morceau) > 2:
            run = paragraphe.add_run(morceau[1:-1])
            run.italic = True
        elif morceau.startswith("`") and morceau.endswith("`") and len(morceau) > 2:
            run = paragraphe.add_run(morceau[1:-1])
            run.font.name = "Consolas"
            run.font.size = Pt((taille or 10.5) - 0.8)
            run.font.color.rgb = RGBColor(0xC7, 0x25, 0x4E)
            shd = OxmlElement("w:shd")
            shd.set(qn("w:val"), "clear")
            shd.set(qn("w:color"), "auto")
            shd.set(qn("w:fill"), "F2F2F2")
            run._r.get_or_add_rPr().append(shd)
            continue
        elif morceau.startswith("[") and "](" in morceau and morceau.endswith(")"):
            m = re.match(r"\[([^\]]+)\]\(([^)]+)\)", morceau)
            if m:
                lien(paragraphe, m.group(1), m.group(2), taille=taille)
                continue
            run = paragraphe.add_run(morceau)
        else:
            run = paragraphe.add_run(morceau)
        if taille:
            run.font.size = Pt(taille)
        if couleur:
            run.font.color.rgb = couleur
        if gras:
            run.bold = True
        if italique:
            run.italic = True


def configurer_styles(doc: Document) -> None:
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = RGBColor(0x26, 0x26, 0x26)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.12
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")

    h1 = doc.styles["Heading 1"]
    h1.font.name = "Calibri Light"
    h1.font.size = Pt(26)
    h1.font.bold = True
    h1.font.color.rgb = BLEU_FONCE
    h1.paragraph_format.space_before = Pt(6)
    h1.paragraph_format.space_after = Pt(10)
    h1.paragraph_format.keep_with_next = True

    h2 = doc.styles["Heading 2"]
    h2.font.name = "Calibri Light"
    h2.font.size = Pt(17)
    h2.font.bold = True
    h2.font.color.rgb = BLEU
    h2.paragraph_format.space_before = Pt(4)
    h2.paragraph_format.space_after = Pt(8)
    h2.paragraph_format.keep_with_next = True
    h2.paragraph_format.page_break_before = True

    h3 = doc.styles["Heading 3"]
    h3.font.name = "Calibri"
    h3.font.size = Pt(12.5)
    h3.font.bold = True
    h3.font.color.rgb = BLEU_FONCE
    h3.paragraph_format.space_before = Pt(12)
    h3.paragraph_format.space_after = Pt(4)
    h3.paragraph_format.keep_with_next = True

    for nom in ("List Bullet", "List Number"):
        style = doc.styles[nom]
        style.font.name = "Calibri"
        style.font.size = Pt(10.5)
        style.paragraph_format.space_after = Pt(3)


def mise_en_page(doc: Document) -> None:
    section = doc.sections[0]
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.1)
    section.bottom_margin = Cm(2.0)
    section.left_margin = Cm(2.3)
    section.right_margin = Cm(2.3)
    section.different_first_page_header_footer = True

    # En-tête (à partir de la 2e page)
    entete = section.header.paragraphs[0]
    entete.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = entete.add_run("Guide Git et GitHub  ·  Gaëlle Giroux")
    run.font.size = Pt(8)
    run.font.color.rgb = GRIS_CLAIR
    bordure(entete, "bottom", "D9D9D9", 4)

    # Pied de page : titre à gauche, numéro à droite
    pied = section.footer.paragraphs[0]
    pied.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = pied.add_run("Page ")
    run.font.size = Pt(8.5)
    run.font.color.rgb = GRIS_CLAIR
    champ(pied, "PAGE", "1")
    for r in pied.runs:
        r.font.size = Pt(8.5)
        r.font.color.rgb = GRIS_CLAIR

    # Demander à Word de mettre les champs à jour à l'ouverture.
    # L'élément doit être inséré au bon endroit dans le schéma OOXML.
    settings = doc.settings.element
    maj = OxmlElement("w:updateFields")
    maj.set(qn("w:val"), "true")
    settings.insert_element_before(
        maj,
        "w:hdrShapeDefaults", "w:footnotePr", "w:endnotePr", "w:compat",
        "w:docVars", "w:rsids", "m:mathPr", "w:attachedSchema",
        "w:themeFontLang", "w:clrSchemeMapping", "w:doNotIncludeSubdocsInStats",
        "w:doNotAutoCompressPictures", "w:forceUpgrade", "w:captions",
        "w:readModeInkLockDown", "w:smartTagType", "w:schemaLibrary",
        "w:shapeDefaults", "w:doNotEmbedSmartTags", "w:decimalSymbol",
        "w:listSeparator",
    )


def page_de_garde(doc: Document, meta: dict, citation: list[str]) -> None:
    for _ in range(2):
        doc.add_paragraph()

    p = doc.add_paragraph()
    r = p.add_run("GUIDE PRATIQUE")
    r.font.size = Pt(10)
    r.font.bold = True
    r.font.color.rgb = ORANGE
    r.font.name = "Calibri"

    titre = doc.add_paragraph()
    titre.paragraph_format.space_before = Pt(10)
    titre.paragraph_format.space_after = Pt(2)
    r = titre.add_run(meta.get("title", "Git et GitHub"))
    r.font.size = Pt(44)
    r.font.bold = True
    r.font.color.rgb = BLEU_FONCE
    r.font.name = "Calibri Light"

    sous_titre = doc.add_paragraph()
    sous_titre.paragraph_format.space_after = Pt(6)
    r = sous_titre.add_run(meta.get("subtitle", ""))
    r.font.size = Pt(22)
    r.font.color.rgb = BLEU
    r.font.name = "Calibri Light"
    bordure(sous_titre, "bottom", "F05032", 12)

    tagline = doc.add_paragraph()
    tagline.paragraph_format.space_before = Pt(8)
    tagline.paragraph_format.space_after = Pt(28)
    r = tagline.add_run(meta.get("tagline", ""))
    r.font.size = Pt(12)
    r.italic = True
    r.font.color.rgb = GRIS

    for texte in citation:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.3)
        p.paragraph_format.right_indent = Cm(0.3)
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(8)
        ombre(p, "F2F6FB")
        bordure(p, "left", "2E74B5", 24)
        ecrire_inline(p, texte, taille=10.5, couleur=RGBColor(0x33, 0x33, 0x33))

    for _ in range(3):
        doc.add_paragraph()

    for cle, taille, gras, couleur in (
        ("author", 13, True, BLEU_FONCE),
        ("role", 10.5, False, GRIS),
    ):
        if meta.get(cle):
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(meta[cle])
            r.font.size = Pt(taille)
            r.bold = gras
            r.font.color.rgb = couleur

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    r = p.add_run(f"{meta.get('date', '')}   ·   Version {meta.get('version', '1.0')}")
    r.font.size = Pt(9.5)
    r.font.color.rgb = GRIS_CLAIR

    doc.add_page_break()


def ajouter_sommaire_word(doc: Document) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run("Sommaire")
    r.font.size = Pt(24)
    r.bold = True
    r.font.color.rgb = BLEU_FONCE
    r.font.name = "Calibri Light"
    bordure(p, "bottom", "F05032", 8)

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    champ(p, r'TOC \o "2-3" \h \z \u', "Sommaire — appuyez sur F9 pour mettre à jour")
    # Pas de saut de page explicite ici : le premier titre de chapitre
    # (style « Titre 2 ») commence déjà sur une nouvelle page.


def ajouter_code(doc: Document, lignes: list[str], langage: str) -> None:
    if not lignes:
        return
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.25)
    p.paragraph_format.right_indent = Cm(0.15)
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(10)
    p.paragraph_format.line_spacing = 1.0
    ombre(p, "F5F7FA")
    bordure(p, "left", "2E74B5", 18)
    colorer = langage in {"bash", "sh", "shell", "powershell", "ps1", "yaml", "yml", "python", "py", "text", "gitignore"}

    for index, ligne in enumerate(lignes):
        if index:
            p.add_run().add_break()
        if colorer and "#" in ligne:
            avant, _, apres = ligne.partition("#")
            if avant.strip() == "" or avant.count("'") % 2 == 0:
                run = p.add_run(avant)
                run.font.name = "Consolas"
                run.font.size = Pt(9)
                commentaire = p.add_run("#" + apres)
                commentaire.font.name = "Consolas"
                commentaire.font.size = Pt(9)
                commentaire.font.color.rgb = VERT
                continue
        run = p.add_run(ligne if ligne else " ")
        run.font.name = "Consolas"
        run.font.size = Pt(9)


def ajouter_tableau(doc: Document, entetes: list[str], rangees: list[list[str]]) -> None:
    colonnes = len(entetes)
    table = doc.add_table(rows=1, cols=colonnes)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True

    entete = table.rows[0]
    trPr = entete._tr.get_or_add_trPr()
    tblHeader = OxmlElement("w:tblHeader")
    tblHeader.set(qn("w:val"), "true")
    trPr.append(tblHeader)

    for index, texte in enumerate(entetes):
        cellule = entete.cells[index]
        cellule._tc.get_or_add_tcPr().append(OxmlElement("w:shd"))
        shd = cellule._tc.get_or_add_tcPr().find(qn("w:shd"))
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:color"), "auto")
        shd.set(qn("w:fill"), "1F3864")
        para = cellule.paragraphs[0]
        para.paragraph_format.space_after = Pt(2)
        ecrire_inline(para, texte, taille=9.5, couleur=RGBColor(0xFF, 0xFF, 0xFF), gras=True)

    for index, rangee in enumerate(rangees):
        cellule_row = table.add_row()
        cellule_row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        for col in range(colonnes):
            texte = rangee[col] if col < len(rangee) else ""
            cellule = cellule_row.cells[col]
            if index % 2 == 1:
                shd = OxmlElement("w:shd")
                shd.set(qn("w:val"), "clear")
                shd.set(qn("w:color"), "auto")
                shd.set(qn("w:fill"), "F2F6FB")
                cellule._tc.get_or_add_tcPr().append(shd)
            para = cellule.paragraphs[0]
            para.paragraph_format.space_after = Pt(2)
            ecrire_inline(para, texte, taille=9)

    # léger espace après le tableau
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 0.6


def ajouter_citation(doc: Document, paragraphes: list[str]) -> None:
    for texte in paragraphes:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.3)
        p.paragraph_format.right_indent = Cm(0.2)
        p.paragraph_format.space_before = Pt(5)
        p.paragraph_format.space_after = Pt(7)
        ombre(p, "FFF8E6")
        bordure(p, "left", "F0B429", 20)
        ecrire_inline(p, texte, taille=10.2)


def ajouter_liste(doc: Document, elements: list[str], ordonnee: bool) -> None:
    style = "List Number" if ordonnee else "List Bullet"
    for element in elements:
        case = re.match(r"^\[([ xX])\]\s+(.*)$", element)
        if case:
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.75)
            p.paragraph_format.first_line_indent = Cm(-0.35)
            p.paragraph_format.space_after = Pt(2)
            symbole = "☐" if case.group(1).lower() != "x" else "☑"
            r = p.add_run(f"{symbole}  ")
            r.font.size = Pt(11)
            ecrire_inline(p, case.group(2), taille=10.2)
            continue
        p = doc.add_paragraph(style=style)
        p.paragraph_format.space_after = Pt(2)
        ecrire_inline(p, element, taille=10.5)


def construire_docx(meta: dict, texte: str) -> None:
    blocs = analyser(texte)
    doc = Document()
    configurer_styles(doc)
    mise_en_page(doc)

    # Repérer le sommaire et la citation d'introduction
    index_sommaire = next(
        (i for i, b in enumerate(blocs) if b["type"] == "titre" and b["texte"].strip().lower() == "sommaire"),
        None,
    )
    prefixe = blocs[: index_sommaire] if index_sommaire is not None else blocs
    citation = [p for b in prefixe if b["type"] == "citation" for p in b["paragraphes"]]
    page_de_garde(doc, meta, citation)
    ajouter_sommaire_word(doc)

    corps = blocs[index_sommaire + 1 :] if index_sommaire is not None else blocs

    for bloc in corps:
        genre = bloc["type"]
        if genre == "titre":
            niveau = bloc["niveau"]
            # Word n'interprète pas le Markdown : on retire les backticks,
            # le gras et les liens des titres.
            titre = sans_balises(bloc["texte"])
            if niveau == 1:
                doc.add_heading(titre, level=1)
            elif niveau == 2:
                doc.add_heading(titre, level=2)
            elif niveau == 3:
                doc.add_heading(titre, level=3)
            else:
                p = doc.add_paragraph()
                p.paragraph_format.space_before = Pt(10)
                p.paragraph_format.keep_with_next = True
                r = p.add_run(titre)
                r.bold = True
                r.font.size = Pt(11)
                r.font.color.rgb = BLEU_FONCE
        elif genre == "paragraphe":
            if bloc_est_image_seule(bloc["texte"]):
                continue
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            ecrire_inline(p, bloc["texte"])
        elif genre == "liste":
            ajouter_liste(doc, bloc["elements"], bloc["ordonnee"])
        elif genre == "code":
            ajouter_code(doc, bloc["lignes"], bloc["langage"])
        elif genre == "tableau":
            ajouter_tableau(doc, bloc["entetes"], bloc["rangees"])
        elif genre == "citation":
            ajouter_citation(doc, bloc["paragraphes"])
        elif genre == "hr":
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(6)
            bordure(p, "bottom", "D9D9D9", 6)

    doc.core_properties.title = f"{meta.get('title', 'Git et GitHub')} — {meta.get('subtitle', '')}"
    doc.core_properties.author = meta.get("author", "")
    doc.core_properties.subject = "Guide pratique Git et GitHub pour débutants"
    doc.core_properties.keywords = "Git, GitHub, versioning, collaboration, tutoriel, débutant"
    doc.save(SORTIE_DOCX)
    print(f"Word   : {SORTIE_DOCX.relative_to(RACINE)}")


# ---------------------------------------------------------------------------
# HTML
# ---------------------------------------------------------------------------

CSS = """
:root {
  --bleu: #2e74b5;
  --bleu-fonce: #1f3864;
  --orange: #f05032;
  --encre: #24292f;
  --gris: #57606a;
  --fond: #ffffff;
  --fond-doux: #f6f8fa;
  --bord: #d8dee4;
  --code: #f5f7fa;
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; scroll-padding-top: 24px; }
body {
  margin: 0;
  color: var(--encre);
  background: var(--fond);
  font-family: "Segoe UI", "Inter", system-ui, -apple-system, Roboto, sans-serif;
  font-size: 17px;
  line-height: 1.65;
}
a { color: var(--bleu); text-decoration: none; }
a:hover { text-decoration: underline; }

.hero {
  background: linear-gradient(135deg, #1f3864 0%, #2e74b5 70%, #3d8bd4 100%);
  color: #fff;
  padding: 64px 24px 56px;
}
.hero-inner { max-width: 1100px; margin: 0 auto; }
.kicker {
  text-transform: uppercase;
  letter-spacing: .18em;
  font-size: 12px;
  font-weight: 700;
  color: #ffb3a1;
  margin: 0 0 12px;
}
.hero h1 { margin: 0; font-size: clamp(38px, 6vw, 64px); line-height: 1.05; font-weight: 800; }
.hero .subtitle { margin: 10px 0 6px; font-size: clamp(20px, 3vw, 28px); font-weight: 400; color: #dbe9f7; }
.hero .tagline { margin: 18px 0 26px; max-width: 720px; color: #eaf2fb; font-size: 18px; }
.hero blockquote {
  margin: 24px 0 0;
  max-width: 800px;
  background: #fff8e6;
  color: #3b3b3b;
  border-left: 5px solid #f0b429;
  padding: 16px 20px;
}
.hero blockquote p { margin: 6px 0; }
.cover-note { margin: 18px 0 0; font-size: 13px; color: #d6e6f6; letter-spacing: .02em; }
.badges { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 26px; }
.badges img { height: 22px; }
.meta { display: flex; flex-wrap: wrap; gap: 10px 22px; font-size: 14px; color: #d6e6f6; }
.actions { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 28px; }
.btn {
  display: inline-flex; align-items: center; gap: 8px;
  padding: 10px 16px; border-radius: 8px; font-weight: 600; font-size: 14px;
  background: #fff; color: var(--bleu-fonce); border: 1px solid transparent;
}
.btn:hover { text-decoration: none; transform: translateY(-1px); }
.btn.ghost { background: transparent; color: #fff; border-color: rgba(255,255,255,.45); }

.layout { max-width: 1100px; margin: 0 auto; padding: 40px 24px 80px; display: grid; grid-template-columns: 280px 1fr; gap: 48px; }
aside { position: sticky; top: 24px; align-self: start; max-height: calc(100vh - 48px); overflow-y: auto; }
aside .toc-title { font-size: 12px; text-transform: uppercase; letter-spacing: .12em; color: var(--gris); font-weight: 700; margin: 0 0 10px; }
aside ul { list-style: none; padding: 0; margin: 0; border-left: 2px solid var(--bord); }
aside li { margin: 0; }
aside a { display: block; padding: 4px 0 4px 12px; font-size: 13.5px; color: var(--gris); border-left: 2px solid transparent; margin-left: -2px; line-height: 1.35; }
aside a:hover { color: var(--bleu); text-decoration: none; border-left-color: var(--bleu); }
aside ul ul a { padding-left: 24px; font-size: 12.5px; }

main { min-width: 0; }
main h1 { font-size: 34px; color: var(--bleu-fonce); border-bottom: 3px solid var(--orange); padding-bottom: 10px; margin-top: 0; }
main h2 { font-size: 27px; color: var(--bleu); margin-top: 56px; padding-top: 6px; border-bottom: 1px solid var(--bord); padding-bottom: 8px; }
main h3 { font-size: 20px; color: var(--bleu-fonce); margin-top: 32px; }
main h4 { font-size: 17px; color: var(--bleu-fonce); }
main p { margin: 14px 0; }
main ul, main ol { padding-left: 26px; }
main li { margin: 6px 0; }
main li input { margin-right: 8px; }
main code {
  font-family: "Cascadia Code", "Fira Code", Consolas, monospace;
  font-size: .88em;
  background: var(--code);
  border: 1px solid #e6e9ee;
  border-radius: 4px;
  padding: .12em .35em;
  color: #b3184a;
}
main pre {
  background: var(--code);
  border: 1px solid #e3e8ef;
  border-left: 4px solid var(--bleu);
  border-radius: 8px;
  padding: 16px 18px;
  overflow-x: auto;
  font-size: 14px;
  line-height: 1.55;
  position: relative;
}
main pre code { background: none; border: 0; padding: 0; color: #1f2937; font-size: 13.5px; }
blockquote {
  margin: 20px 0;
  padding: 14px 18px;
  background: #fff8e6;
  border-left: 4px solid #f0b429;
  border-radius: 6px;
  color: #3b3b3b;
}
blockquote p { margin: 6px 0; }
table { width: 100%; border-collapse: collapse; margin: 22px 0; font-size: 14.5px; display: block; overflow-x: auto; }
thead { background: var(--bleu-fonce); color: #fff; }
th, td { padding: 9px 12px; border: 1px solid var(--bord); text-align: left; vertical-align: top; }
tbody tr:nth-child(even) { background: #f2f6fb; }
hr { border: 0; border-top: 1px solid var(--bord); margin: 36px 0; }
.copy-btn {
  position: absolute; top: 8px; right: 8px;
  font: 600 11px/1 "Segoe UI", sans-serif;
  background: #fff; color: var(--gris); border: 1px solid var(--bord);
  border-radius: 5px; padding: 6px 9px; cursor: pointer; opacity: 0; transition: opacity .15s;
}
pre:hover .copy-btn { opacity: 1; }
.copy-btn:hover { color: var(--bleu); border-color: var(--bleu); }

footer { background: #0f1c33; color: #c3d2e6; padding: 34px 24px; font-size: 14px; }
footer .inner { max-width: 1100px; margin: 0 auto; display: flex; flex-wrap: wrap; gap: 12px; justify-content: space-between; }
footer a { color: #9cc4ee; }

@media (max-width: 920px) {
  .layout { grid-template-columns: 1fr; gap: 24px; }
  aside { position: static; max-height: none; border: 1px solid var(--bord); border-radius: 10px; padding: 16px; background: var(--fond-doux); }
  aside ul { border-left: 0; columns: 2; column-gap: 18px; }
  aside ul ul { columns: 1; break-inside: avoid; }
}
@media print {
  .hero { background: none; color: #000; padding: 0 0 24px; border-bottom: 3px solid #000; page-break-after: always; }
  .hero .kicker, .hero .tagline, .hero .meta { color: #333; }
  .hero .subtitle { color: #222; }
  .hero blockquote { background: #fff8e6; color: #333; }
  .hero .cover-note { color: #333; }
  .badges, .actions, aside, footer .inner a, .copy-btn { display: none !important; }
  footer { display: none !important; }
  .layout { display: block; padding: 0; max-width: none; }
  main h1 { margin-top: 0; }
  main h2, main h3, main h4 { page-break-after: avoid; }
  main pre { page-break-inside: auto; }
  main pre.keep { page-break-inside: avoid; }
  table, blockquote { page-break-inside: auto; }
  main pre code { white-space: pre-wrap; overflow-wrap: anywhere; }
  tr, li, p { page-break-inside: avoid; }
  a { color: #000; text-decoration: none; }
  body { font-size: 10.5pt; line-height: 1.5; }
  @page { margin: 16mm 15mm; }
}
"""

JS = """
document.querySelectorAll('main pre').forEach(function (pre) {
  const btn = document.createElement('button');
  btn.className = 'copy-btn';
  btn.textContent = 'Copier';
  btn.addEventListener('click', function () {
    const code = pre.querySelector('code');
    navigator.clipboard.writeText(code ? code.innerText : pre.innerText).then(function () {
      btn.textContent = 'Copié ✓';
      setTimeout(function () { btn.textContent = 'Copier'; }, 1600);
    });
  });
  pre.appendChild(btn);
});
document.querySelectorAll('aside a').forEach(function (a) {
  a.addEventListener('click', function () {
    if (window.innerWidth < 920) { window.scrollTo({ top: 0 }); }
  });
});
"""


def construire_html(meta: dict, texte: str) -> None:
    # On retire le sommaire Markdown : la navigation latérale le remplace.
    corps_md = re.sub(r"<!-- TOC -->.*?<!-- /TOC -->", "", texte, flags=re.S)

    md = markdown.Markdown(
        extensions=["extra", "sane_lists", "toc"],
        extension_configs={
            "toc": {
                "slugify": slugifier,
                "toc_depth": "2-3",
                "permalink": False,
            }
        },
    )
    corps = md.convert(corps_md)

    # PDF : garder ensemble les blocs de code courts (schémas, snippets), mais
    # laisser les longues listes de code se poursuivre sur la page suivante afin
    # d'éviter de grands blancs en bas de page.
    def _pre_keep(m):
        bloc = m.group(0)
        texte_code = html.unescape(re.sub(r"<[^>]+>", "", bloc))
        nb_lignes = texte_code.rstrip("\n").count("\n") + 1
        if nb_lignes <= 22:
            return bloc.replace("<pre>", '<pre class="keep">', 1)
        return bloc

    corps = re.sub(r"<pre>.*?</pre>", _pre_keep, corps, flags=re.S)

    # Le titre principal et les badges sont déjà dans l'en-tête HTML.
    corps = re.sub(r"<h1[^>]*>.*?</h1>\s*", "", corps, count=1, flags=re.S)
    corps = re.sub(r"<p>\s*(<img[^>]*>\s*)+</p>\s*", "", corps, count=1)
    corps = re.sub(r"<h2[^>]*>Sommaire</h2>\s*", "", corps, count=1)

    # Déplacer le chapeau d'introduction dans l'en-tête (page de garde du PDF)
    intro_html = ""
    m = re.search(r"<blockquote>.*?</blockquote>\s*", corps, re.S)
    if m:
        intro_html = m.group(0)
        corps = corps[: m.start()] + corps[m.end():]

    def toc_html(tokens, profondeur=1):
        if not tokens:
            return ""
        items = []
        for token in tokens:
            if token["name"].strip().lower() == "sommaire":
                continue
            enfants = toc_html(token.get("children", []), profondeur + 1)
            items.append(
                f'<li><a href="#{token["id"]}">{html.escape(token["name"])}</a>{enfants}</li>'
            )
        return "<ul>" + "".join(items) + "</ul>"

    navigation = toc_html(md.toc_tokens)

    date = meta.get("date", "")
    annee = date.split()[-1] if date else ""
    badges = "".join(
        f'<img src="{src}" alt="{alt}">'
        for src, alt in [
            ("https://img.shields.io/badge/Git-versionning-F05032?logo=git&logoColor=white", "Git"),
            ("https://img.shields.io/badge/GitHub-collaboration-181717?logo=github&logoColor=white", "GitHub"),
            ("https://img.shields.io/badge/niveau-débutant-2E74B5", "Niveau débutant"),
            ("https://img.shields.io/badge/licence-MIT-green", "Licence MIT"),
        ]
    )

    page = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(meta.get('title', 'Git et GitHub'))} — {html.escape(meta.get('subtitle', ''))}</title>
<meta name="description" content="Guide pratique Git et GitHub pour débutants : installation, commandes, branches, Pull Requests, bonnes pratiques et dépannage.">
<meta name="author" content="{html.escape(meta.get('author', ''))}">
<meta property="og:title" content="Git et GitHub — Le guide complet du débutant">
<meta property="og:description" content="Comprendre, installer, versionner, collaborer : un guide complet et accessible.">
<meta property="og:type" content="article">
<style>{CSS}</style>
</head>
<body>
<header class="hero">
  <div class="hero-inner">
    <p class="kicker">Guide pratique · {html.escape(annee)}</p>
    <h1>{html.escape(meta.get('title', 'Git et GitHub'))}</h1>
    <p class="subtitle">{html.escape(meta.get('subtitle', ''))}</p>
    <p class="tagline">{html.escape(meta.get('tagline', ''))}</p>
    <div class="badges">{badges}</div>
    <div class="meta">
      <span><strong>Auteur</strong> · {html.escape(meta.get('author', ''))}</span>
      <span><strong>Niveau</strong> · Débutant</span>
      <span><strong>Version</strong> · {html.escape(meta.get('version', '1.0'))}</span>
      <span><strong>Mise à jour</strong> · {html.escape(date)}</span>
    </div>
    {intro_html}
    <div class="actions">
      <a class="btn" href="Guide_Git_GitHub_Debutant.pdf" download>Télécharger le PDF</a>
      <a class="btn ghost" href="Guide_Git_GitHub_Debutant.docx" download>Version Word</a>
      <a class="btn ghost" href="GUIDE_GIT_GITHUB.md" download>Version Markdown</a>
      <a class="btn ghost" href="#" onclick="window.print(); return false;">Imprimer</a>
    </div>
    <p class="cover-note">18 chapitres · 4 annexes · modèles prêts à l'emploi · licence MIT</p>
  </div>
</header>

<div class="layout">
  <aside>
    <p class="toc-title">Sommaire</p>
    {navigation}
  </aside>
  <main>
    {corps}
  </main>
</div>

<footer>
  <div class="inner">
    <span>© {html.escape(annee)} {html.escape(meta.get('author', ''))} — Guide Git et GitHub, licence MIT.</span>
    <span><a href="https://docs.github.com/fr">Documentation GitHub</a> · <a href="https://git-scm.com/book/fr/v2">Pro Git</a></span>
  </div>
</footer>
<script>{JS}</script>
</body>
</html>
"""
    SORTIE_HTML.write_text(page, encoding="utf-8")
    print(f"HTML   : {SORTIE_HTML.relative_to(RACINE)}")


def main() -> None:
    meta, _ = lire_source()
    texte = mettre_a_jour_markdown()
    construire_docx(meta, texte)
    construire_html(meta, texte)
    print("Terminé.")


if __name__ == "__main__":
    main()
