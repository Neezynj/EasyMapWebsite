"""
EasyMap — Générateur de carte interactive personnalisée (Région Parisienne).

Charge les lieux depuis data/places.json et exporte la carte dans output/map_interactive.html.

Usage :
    python src/main.py
"""

import json
from pathlib import Path

import folium
from folium import plugins
from folium.plugins import BeautifyIcon, FloatImage

# ---------------------------------------------------------------------------
# Chemins du projet (ancrés sur la racine, indépendamment du répertoire courant)
# ---------------------------------------------------------------------------
ROOT = Path(__file__).parent.parent
DATA_FILE = ROOT / "data" / "places.json"
OUTPUT_FILE = ROOT / "output" / "map_interactive.html"

# ---------------------------------------------------------------------------
# Styles visuels par catégorie de lieu
# Ajouter un nouveau type ici suffit pour qu'il apparaisse dans la légende.
# ---------------------------------------------------------------------------
TYPE_STYLES: dict[str, dict] = {
    "home": {
        "legend_label": "Logement",
        "icon": "home",
        "background_color": "darkblue",
        "text_color": "white",
        "border_color": "white",
        "legend_icon_class": "fa-home",
    },
    "work": {
        "legend_label": "Travail",
        "icon": "briefcase",
        "background_color": "darkred",
        "text_color": "white",
        "border_color": "white",
        "legend_icon_class": "fa-briefcase",
    },
    "bar": {
        "legend_label": "Bars",
        "icon": "beer",
        "background_color": "orange",
        "text_color": "white",
        "border_color": "white",
        "legend_icon_class": "fa-beer",
    },
    "gym": {
        "legend_label": "Salle de sport",
        "icon": "dumbbell",
        "background_color": "green",
        "text_color": "white",
        "border_color": "white",
        "legend_icon_class": "fa-dumbbell",
    },
    "park": {
        "legend_label": "Parcs / lieux chill",
        "icon": "tree",
        "background_color": "darkgreen",
        "text_color": "white",
        "border_color": "white",
        "legend_icon_class": "fa-tree",
    },
    "shop": {
        "legend_label": "Supermarchés / courses",
        "icon": "shopping-cart",
        "background_color": "purple",
        "text_color": "white",
        "border_color": "white",
        "legend_icon_class": "fa-shopping-cart",
    },
    "friend": {
        "legend_label": "Chez des amis",
        "icon": "user-friends",
        "background_color": "brown",
        "text_color": "white",
        "border_color": "white",
        "legend_icon_class": "fa-user-friends",
    },
    "transport": {
        "legend_label": "Transports (gare, métro, etc.)",
        "icon": "train",
        "background_color": "black",
        "text_color": "white",
        "border_color": "white",
        "legend_icon_class": "fa-train",
    },
}


def load_places(filepath: Path) -> list[dict]:
    """Charge la liste des lieux depuis un fichier JSON.

    Args:
        filepath: Chemin vers le fichier JSON contenant les lieux.

    Returns:
        Liste de dictionnaires représentant chaque lieu
        (clés attendues : name, lat, lon, type, description).
    """
    with open(filepath, encoding="utf-8") as f:
        return json.load(f)


def build_map(center: list[float]) -> folium.Map:
    """Initialise et retourne une carte Folium.

    Args:
        center: Coordonnées [latitude, longitude] du centre de la carte.

    Returns:
        Objet folium.Map prêt à recevoir des marqueurs.
    """
    return folium.Map(
        location=center,
        tiles="CartoDB positron",
        width="100%",
        height="100%",
    )


def add_markers(m: folium.Map, places: list[dict], type_styles: dict) -> None:
    """Ajoute un marqueur BeautifyIcon sur la carte pour chaque lieu.

    Args:
        m: Carte Folium cible.
        places: Liste des lieux à afficher.
        type_styles: Dictionnaire des styles visuels indexé par type de lieu.
    """
    for place in places:
        style = type_styles.get(place["type"], type_styles["home"])

        icon = BeautifyIcon(
            icon=style["icon"],
            icon_shape="marker",
            border_color=style["border_color"],
            text_color=style["text_color"],
            background_color=style["background_color"],
        )

        # Miniature du lieu : image_url personnalisée dans le JSON prioritaire,
        # sinon carte statique générée automatiquement depuis les coordonnées
        # (Wikimedia Maps API — gratuit, sans clé API).
        image_url = place.get("image_url") or (
            f"https://maps.wikimedia.org/img/osm-intl,16,"
            f"{place['lat']},{place['lon']},290x160.png"
        )

        popup_html = (
            f'<img src="{image_url}" width="290" style="border-radius:5px;display:block;margin-bottom:7px;" '
            f'onerror="this.style.display=\'none\'">'
            f"<b>{place['name']}</b><br>"
            f"{place['description']}<br>"
            f"<i>Catégorie : {style['legend_label']}</i>"
        )

        folium.Marker(
            location=[place["lat"], place["lon"]],
            tooltip=place["name"],
            popup=folium.Popup(popup_html, max_width=310),
            icon=icon,
        ).add_to(m)


def add_legend(m: folium.Map, type_styles: dict) -> None:
    """Génère et injecte une légende HTML dans la carte.

    La légende est construite automatiquement à partir de TYPE_STYLES :
    ajouter un type dans ce dictionnaire suffit pour qu'il apparaisse.

    Args:
        m: Carte Folium cible.
        type_styles: Dictionnaire des styles (source de vérité pour la légende).
    """
    legend_items_html = "".join(
        f'<div style="margin-bottom:4px;">'
        f'&nbsp;<i class="fa {style["legend_icon_class"]}" style="width:14px;"></i>'
        f'<span> &nbsp; {style["legend_label"]}</span>'
        f"</div>\n"
        for style in type_styles.values()
    )

    legend_html = f"""
<div style="
    position: fixed;
    top: 50px; left: 50px;
    z-index: 9999;
    background-color: white;
    border: 2px solid grey;
    border-radius: 3px;
    padding: 10px;
    font-size: 14px;
">
    <b>Légende des lieux</b><br>
    {legend_items_html}
    <hr style="margin:4px 0;">
    <small>Survole un point pour voir le nom,<br>clique dessus pour plus d'informations.</small>
</div>
"""
    m.get_root().html.add_child(folium.Element(legend_html))


def add_extras(m: folium.Map) -> None:
    """Ajoute les éléments cartographiques complémentaires.

    Éléments ajoutés : mini-map de navigation, barre d'échelle, flèche du nord.

    Args:
        m: Carte Folium cible.
    """
    plugins.MiniMap(zoom_level_offset=-7).add_to(m)
    m.control_scale = True

    north_arrow_url = (
        "https://upload.wikimedia.org/wikipedia/commons/8/84/North_Pointer.svg"
    )
    FloatImage(north_arrow_url, bottom=75, left=85, scale=0.2).add_to(m)


def main() -> None:
    """Point d'entrée principal : charge les données, construit et exporte la carte."""
    places = load_places(DATA_FILE)

    map_center = [48.8566, 2.3522]  # Paris — centre par défaut
    m = build_map(map_center)

    add_markers(m, places, TYPE_STYLES)
    add_legend(m, TYPE_STYLES)
    add_extras(m)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    m.save(str(OUTPUT_FILE))
    print(f"Carte enregistrée : {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
