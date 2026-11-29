# Retire les emojis d'une page : les décoratifs (suivis d'une espace) disparaissent, les autres sont remplacés
# à l'affichage par des pictogrammes vectoriels (texte HTML, SVG et canvas).
# Usage : python3 sans_emoji.py fichier.html
import re, sys, json
f = sys.argv[1]; s = open(f, encoding='utf-8').read()
VS = '️?'
EMO = r'(?![✓✔✗✘✕★☆➜➤➔])[\U0001F300-\U0001FAFF☀-➿⭐⭕⏱⏳⬇]'
# 1) préfixes décoratifs : « 🎯 Titre », « … ✨ » → supprimés
s = re.sub(r' ' + EMO + VS + r'(?=<|\'|"|$)', '', s)            # « texte ✨</div> »
s = re.sub(EMO + VS + r' (?=\S)', '', s)                           # « 🎯 Titre »
s = s.replace("content: '📖 DÉFINITION'", "content: 'DÉFINITION'").replace("content: '🎮 INTERACTIF'", "content: 'INTERACTIF'")
# 2) pictogrammes vectoriels (24×24, trait = couleur courante)
P = {
 '💰': '<circle cx="12" cy="13" r="7"/><path d="M12 9v8M14.5 10.5c-.5-1-1.5-1.3-2.5-1.3-1.4 0-2.5.8-2.5 1.9 0 2.6 5 1.4 5 4 0 1.1-1.1 1.9-2.5 1.9-1 0-2-.4-2.5-1.3M9 4h6l-1.5 2.5h-3z"/>',
 '🤝': '<path d="M3 11l4-4 4 2 3-2 7 5-3 3M7 7l-4 4 6 6 2-1M11 16l2 2 2-1M13 14l2 2 2-1"/>',
 '🌱': '<path d="M12 21v-9M12 12c0-4-3-7-8-7 0 5 3 7 8 7zM12 14c0-3 2.5-6 8-6 0 4-3 6-8 6z"/>',
 '🌍': '<circle cx="12" cy="12" r="9"/><path d="M5 8c3 0 3 3 5 3s2 3 1 5M14 3c0 3 3 3 3 6s-2 3-1 6"/>',
 '⛏': '<path d="M4 9c4-5 12-5 16 0M12 6l-6 15"/>',
 '🏭': '<path d="M3 21V11l5 3v-3l5 3V6h4l1 15zM7 18h2M12 18h2"/>',
 '🚚': '<path d="M2 7h11v9H2zM13 10h4l4 3v3h-8"/><circle cx="6" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
 '📱': '<rect x="7" y="2" width="10" height="20" rx="2.5"/><path d="M11 18h2"/>',
 '♻': '<path d="M8 6l2-3h4l2 3M17 9l2 3-2 4h-3M7 16H4l-1-3 2-3M9 4l-3 5M18 15l-3 5M8 20l-4-5"/>',
 '🗑': '<path d="M4 7h16M10 7V4h4v3M6 7l1 14h10l1-14M10 11v6M14 11v6"/>',
 '⚡': '<path d="M13 2L5 14h6l-1 8 8-12h-6z"/>',
 '🌳': '<path d="M12 22v-7M12 15a6 6 0 1 0-5-9 5 5 0 0 0 0 8 5 5 0 0 0 10 0 5 5 0 0 0 0-8"/>',
 '🚗': '<path d="M3 15v-3l2-5h14l2 5v3zM5 12h14"/><circle cx="7" cy="16" r="2"/><circle cx="17" cy="16" r="2"/>',
 '🍌': '<path d="M5 5c-1 8 4 14 14 12-7-1-11-6-11-12z"/><path d="M5 5l-1-2"/>',
 '🍶': '<path d="M10 2h4v4l2 3v13H8V9l2-3zM8 13h8"/>',
 '🔋': '<rect x="3" y="7" width="16" height="10" rx="2"/><path d="M19 10h2v4h-2M7 12h3M8.5 10.5v3M13 12h3"/>',
 '📦': '<path d="M3 7l9-4 9 4v10l-9 4-9-4zM3 7l9 4 9-4M12 11v10"/>',
 '🥤': '<path d="M6 6h12l-1.5 16h-9zM9 2l3 4M5 6h14"/>',
 '☕': '<path d="M4 9h12v6a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5zM16 11h2a2 2 0 0 1 0 4h-2M8 3v3M12 3v3"/>',
 '💡': '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5c.8.8 1 1.5 1 2.5h6c0-1 .2-1.7 1-2.5A6 6 0 0 0 12 3z"/>',
 '🥫': '<ellipse cx="12" cy="5" rx="6" ry="2"/><path d="M6 5v14c0 1 3 2 6 2s6-1 6-2V5M6 10h12"/>',
 '🔥': '<path d="M12 22c4 0 7-3 7-7 0-5-4-7-5-12-2 3-3 5-3 7-1-1-2-2-2-4-2 2-4 5-4 9 0 4 3 7 7 7z"/>',
 '🏗': '<path d="M4 21V6M4 6h16M8 6l-4 4M20 6v5M18 11h4v4h-4zM2 21h20"/>',
 '🛒': '<path d="M3 4h3l3 11h10l2-8H7"/><circle cx="10" cy="19" r="1.6"/><circle cx="17" cy="19" r="1.6"/>',
 '❤': '<path d="M12 20s-8-5-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 9c0 6-8 11-8 11z" fill="#f43f5e" stroke="#f43f5e"/>',
 '🖤': '<path d="M12 20s-8-5-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 9c0 6-8 11-8 11z" fill="none" stroke="#64748b"/>',
 '💔': '<path d="M12 20s-8-5-8-11a4.5 4.5 0 0 1 8-2.8l-1 4 3 2-2 3 2 4.8M12 6.2A4.5 4.5 0 0 1 20 9c0 6-8 11-8 11"/>',
 '🌟': '<path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.4 6.7 19.4l1.2-6L3.4 9.3l6-.7z"/>',
 '🎉': '<path d="M3 21l5-14 9 9zM14 3v3M19 8h3M17 4l-2 2M20 12l-2-1"/>',
 '📘': '<path d="M4 4h6a2 2 0 0 1 2 2v14a2 2 0 0 0-2-2H4zM20 4h-6a2 2 0 0 0-2 2v14a2 2 0 0 1 2-2h6z"/>',
 '🎮': '<path d="M6 9h12a4 4 0 0 1 4 4v1a3 3 0 0 1-5.4 1.8L15 14H9l-1.6 1.8A3 3 0 0 1 2 14v-1a4 4 0 0 1 4-4zM7 11.5v3M5.5 13h3"/>',
 '🟢': '<circle cx="12" cy="12" r="8" fill="#4ade80" stroke="#4ade80"/>',
 '🟧': '<rect x="4" y="4" width="16" height="16" rx="3" fill="#fbbf24" stroke="#fbbf24"/>',
 '🟠': '<circle cx="12" cy="12" r="8" fill="#fb923c" stroke="#fb923c"/>',
 '🔴': '<circle cx="12" cy="12" r="8" fill="#fb7185" stroke="#fb7185"/>',
 '⚒': '<path d="M4 20l9-9M14 4l6 6-3 3-6-6zM20 20l-9-9M4 8l4-4 3 3-4 4z"/>',
 '⚔': '<path d="M4 4l10 10M4 4h4l9 9M4 4v4l9 9M14 17l3 3M17 14l3 3M20 4L10 14M20 4h-4M20 4v4M6 17l-2 3M7 18l-3 2"/>',
 '⚖': '<path d="M12 3v18M8 21h8M4 7h16M4 7l-2.5 6a3 3 0 0 0 5 0zM20 7l-2.5 6a3 3 0 0 0 5 0z"/>',
 '⚠': '<path d="M12 3l10 18H2zM12 10v5M12 18h.01"/>',
 '✅': '<rect x="3" y="3" width="18" height="18" rx="4" fill="#22c55e" stroke="#22c55e"/><path d="M7.5 12.5l3 3 6-7" stroke="#fff"/>',
 '✈': '<path d="M10 21l2-1 2 1v-2l-1.5-1.5V13l8.5 3v-2.5L12.5 9V4a1 1 0 0 0-2 0v5L2 11.5V14l8.5-3v6.5L9 19z"/>',
 '✉': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 '✨': '<path d="M10 3l1.8 5.2L17 10l-5.2 1.8L10 17l-1.8-5.2L3 10l5.2-1.8zM18 15l.8 2.2L21 18l-2.2.8L18 21l-.8-2.2L15 18l2.2-.8z"/>',
 '🌽': '<path d="M12 3c3 2 4 6 4 10s-2 8-4 8-4-4-4-8 1-8 4-10zM9.5 9h5M9 13h6M9.5 17h5M12 3v18M6 21c0-5 2-8 6-8M18 21c0-5-2-8-6-8"/>',
 '🌿': '<path d="M5 21C5 11 11 5 20 4c0 9-6 15-15 17zM5 21l9-9M10 16v-4M14 12h-3"/>',
 '🎬': '<rect x="3" y="9" width="18" height="12" rx="1.5"/><path d="M3 9l17-5 1 3-17 5M8 6.5l2 3M13 5l2 3"/>',
 '🏆': '<path d="M7 4h10v5a5 5 0 0 1-10 0zM7 6H4a3 3 0 0 0 3 4M17 6h3a3 3 0 0 1-3 4M12 14v4M8 21h8M9 18h6v3H9z"/>',
 '👍': '<path d="M7 11v10H3V11zM7 11l4-8a2 2 0 0 1 3 2l-1 5h6a2 2 0 0 1 2 2.3l-1.3 7A2 2 0 0 1 17.7 21H7"/>',
 '👑': '<path d="M3 8l4.5 4L12 5l4.5 7L21 8l-2 11H5zM5 19h14"/>',
 '👕': '<path d="M8 3l-5 3 2 5 3-1.5V21h8V9.5l3 1.5 2-5-5-3a4 4 0 0 1-8 0z"/>',
 '💬': '<path d="M4 5h16v11H9l-5 4z"/>',
 '📖': '<path d="M2 5h7a3 3 0 0 1 3 3v13a2 2 0 0 0-2-2H2zM22 5h-7a3 3 0 0 0-3 3v13a2 2 0 0 1 2-2h8z"/>',
 '📚': '<path d="M4 4h4v16H4zM9 4h4v16H9zM14.5 5.5l3.8-1 3.7 14.5-3.8 1zM4 8h4M9 8h4"/>',
 '📝': '<path d="M5 3h10l4 4v14H5zM15 3v4h4M8 11h8M8 15h8M8 19h5"/>',
 '🔍': '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>',
 '🔎': '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>',
 '🔒': '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7.5a4 4 0 0 1 8 0V11M12 15v2.5"/>',
 '🔠': '<path d="M3 18l3.5-12L10 18M4.5 14h4M13 6h4a3 3 0 0 1 0 6h-4zM13 12h5a3 3 0 0 1 0 6h-5z"/>',
 '🔦': '<path d="M3 9l6-6 4 4-6 6zM9 9l9 9 3-3-9-9M14 14l-1.5 1.5"/>',
 '🔮': '<circle cx="12" cy="10" r="7"/><path d="M7 20h10l-1.5-3h-7zM9 8a3 3 0 0 1 3-2"/>',
 '🕵': '<path d="M4 10h16M7 10l1.5-6h7L17 10"/><circle cx="8" cy="15" r="3"/><circle cx="16" cy="15" r="3"/><path d="M11 15h2"/>',
 '🚄': '<path d="M3 17V9c0-3 4-5 10-5 4 0 7 3 8 7v6zM3 12h17M7 7h6M6 21l2-4M18 21l-2-4"/>',
 '🚦': '<rect x="7" y="2" width="10" height="20" rx="3"/><circle cx="12" cy="7" r="1.8"/><circle cx="12" cy="12" r="1.8"/><circle cx="12" cy="17" r="1.8"/>',
 '🚲': '<circle cx="5.5" cy="16" r="3.5"/><circle cx="18.5" cy="16" r="3.5"/><path d="M5.5 16L9 9h7l2.5 7M9 9l3 7h-1.5M8 6h3M15 6h2l-1 3"/>',
 '🛢': '<ellipse cx="12" cy="5" rx="7" ry="2"/><path d="M5 5v14c0 1.1 3.1 2 7 2s7-.9 7-2V5M5 10h14M5 15h14"/>',
 '🥈': '<circle cx="12" cy="15" r="6" fill="#cbd5e1" stroke="#64748b"/><path d="M8 3l4 6 4-6" stroke="#64748b"/>',
 '🥉': '<circle cx="12" cy="15" r="6" fill="#f0b48a" stroke="#b45309"/><path d="M8 3l4 6 4-6" stroke="#b45309"/>',
 '🧮': '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M3 15h18"/><circle cx="8" cy="6" r="1"/><circle cx="12" cy="6" r="1"/><circle cx="10" cy="12" r="1"/><circle cx="15" cy="12" r="1"/><circle cx="7" cy="18" r="1"/><circle cx="16" cy="18" r="1"/>',
 '🎁': '<rect x="3" y="8" width="18" height="5"/><path d="M5 13v8h14v-8M12 8v13M12 8C9 8 7 4 9 3.5S12 8 12 8zM12 8c3 0 5-4 3-4.5S12 8 12 8z"/>',
 '🚂': '<path d="M3 17V8h8v9M11 17V11h8v6M5 8V5h4v3M15 11V7M2 17h20"/><circle cx="7" cy="19" r="2"/><circle cx="16" cy="19" r="2"/>',
 '🚢': '<path d="M3 15h18l-3 5H6zM6 15V9h12v6M9 9V5h6v4M2 21c2 0 2-1 4-1s2 1 4 1 2-1 4-1 2 1 4 1 2-1 4-1"/>',
 '⏱': '<circle cx="12" cy="13.5" r="7.5"/><path d="M12 13.5V9.5M10 2h4M12 2v4M18 7l1.5-1.5"/>',
 '⏳': '<path d="M6 3h12M6 21h12M7 3c0 5 5 6 5 9s-5 4-5 9M17 3c0 5-5 6-5 9s5 4 5 9"/>',
 '⬇': '<path d="M12 4v15M6 13l6 6 6-6"/>',
 '🏠': '<path d="M3 11l9-8 9 8M5 9.5V21h14V9.5M10 21v-6h4v6"/>',
 '⚙': '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/><circle cx="12" cy="12" r="7"/>',
 '📐': '<path d="M3 21V3l18 18zM7 17v-4l4 4zM3 8h2M3 12h2M3 16h2"/>',
 '🪵': '<ellipse cx="17" cy="12" rx="4" ry="6"/><path d="M17 6H6c-2.2 0-4 2.7-4 6s1.8 6 4 6h11M17 10a1.5 2 0 1 0 0 4"/>',
 '📎': '<path d="M20 11l-8.5 8.5a5 5 0 0 1-7-7L13 4a3.5 3.5 0 0 1 5 5l-8.5 8.5a2 2 0 0 1-3-3L14 7"/>',
 '🔩': '<path d="M8 3h8l2 4H6zM9 7v14M15 7v14M9 11l6-2M9 15l6-2M9 19l6-2"/>',
 '🧴': '<path d="M10 2h4v4h-4zM9 6h6l2 4v12H7V10zM7 14h10"/>',
 '🪟': '<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M12 3v18M4 12h16"/>',
 '🪀': '<circle cx="12" cy="15" r="6"/><circle cx="12" cy="15" r="1.5"/><path d="M12 9V2"/>',
 '🔧': '<path d="M14.5 6.5a4 4 0 0 0-5 5L3 18l3 3 6.5-6.5a4 4 0 0 0 5-5l-2.5 2.5-2.5-.5-.5-2.5z"/>',
 '🪨': '<path d="M3 18l2-7 5-5 6 1 4 5 1 6zM10 6l1 5 5 1M5 11l6 0"/>',
 '🪓': '<path d="M5 21L15 8M13 5l3-2 5 5-2 3c-2-2-4-3-6-6z"/>',
 '📊': '<path d="M3 3v18h18M7 17v-5M11 17V8M15 17v-7M19 17V5"/>',
 '🎯': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
 '🪜': '<path d="M7 3l-2 18M17 3l2 18M6.5 7h11M6 12h12M5.5 17h13"/>',
 '🥃': '<path d="M5 6h14l-1.5 14h-11zM6 12h12"/>',
 '🧱': '<path d="M3 5h18v14H3zM3 9.7h18M3 14.3h18M9 5v4.7M15 5v4.7M6 9.7v4.6M12 9.7v4.6M18 9.7v4.6M9 14.3V19M15 14.3V19"/>',
 '⛵': '<path d="M12 3v14M12 4l7 12h-7M12 7l-6 9h6M3 18h18l-2 3H5z"/>',
 '🔗': '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
 '🏛': '<path d="M3 9l9-6 9 6zM5 9v9M9.5 9v9M14.5 9v9M19 9v9M3 21h18M3 18h18"/>',
 '✂': '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8.5 7.5L20 18M8.5 16.5L20 6"/>',
 '🪢': '<path d="M3 12c4 0 5-6 9-6s4 6 0 6-4 6 0 6 5-6 9-6"/>',
 '🏅': '<circle cx="12" cy="15" r="6"/><path d="M8 3l4 6 4-6M12 12.5l.9 1.8 2 .3-1.4 1.4.3 2-1.8-.9-1.8.9.3-2-1.4-1.4 2-.3z"/>',
 '🪖': '<path d="M3 17c0-6 4-11 9-11s9 5 9 11zM2 17h20M12 6v4"/>',
 '🧠': '<path d="M12 4v16M12 4a3 3 0 0 0-5 2 3 3 0 0 0-2 5 3 3 0 0 0 1 5 3 3 0 0 0 6 3M12 4a3 3 0 0 1 5 2 3 3 0 0 1 2 5 3 3 0 0 1-1 5 3 3 0 0 1-6 3"/>',
 '💪': '<path d="M6 9v6M18 9v6M3 10.5v3M21 10.5v3M6 12h12"/>',
 '🍳': '<circle cx="10" cy="12" r="7"/><circle cx="10" cy="12" r="2.5"/><path d="M16 15l6 5"/>',
 '🛍': '<path d="M5 8h14l-1 13H6zM9 8V6a3 3 0 0 1 6 0v2"/>',
 '🟫': '<rect x="4" y="4" width="16" height="16" rx="3" fill="#a16207" stroke="#a16207"/>',
 '🚴': '<circle cx="5.5" cy="17" r="3.5"/><circle cx="18.5" cy="17" r="3.5"/><path d="M5.5 17L9 11h5l4.5 6M14 11l-3-3 2-2M9 11l3 6"/><circle cx="15" cy="4" r="1.5"/>',
 '🧥': '<path d="M9 3h6l5 4-2 4-2-1v11H8V10l-2 1-2-4zM12 6v15M9 3l3 3 3-3"/>',
 '🧶': '<circle cx="12" cy="12" r="8"/><path d="M6 7c4 1 8 5 9 12M4.5 11c4 0 7 3 8 9M9 4.5c4 2 7 6 7.5 11M18 18l3 3"/>',
 '🦴': '<path d="M8 8l8 8M5.5 9.5a2.5 2.5 0 1 1 2-4 2.5 2.5 0 1 1 4 2L9.5 9.5zM18.5 14.5a2.5 2.5 0 1 1-2 4 2.5 2.5 0 1 1-4-2l2-2z"/>',
 '🪚': '<path d="M3 15l12-9 4 4-12 9zM6 16.5l1 1M8.5 14.7l1 1M11 12.8l1 1M15 6l3-3 3 3-3 3"/>',
 '🌉': '<path d="M2 18h20M2 12h20M5 12v6M19 12v6M5 12c2-5 5-7 7-7s5 2 7 7M9 12V8M15 12V8M12 12V5"/>',
 '🔌': '<path d="M8 3v5M16 3v5M6 8h12v4a6 6 0 0 1-12 0zM12 18v3"/>',
 '🍽': '<circle cx="12" cy="12" r="6"/><path d="M3 3v7a2 2 0 0 0 2 2v9M5 3v6M21 3v18M21 3c-2 1-3 4-3 7h3"/>',
 '📈': '<path d="M3 3v18h18M7 15l4-4 3 3 6-7M16 7h4v4"/>',
 '🌡': '<path d="M10 14V5a2 2 0 0 1 4 0v9a4 4 0 1 1-4 0zM12 10v6"/>',
 '🌀': '<path d="M12 12a2 2 0 1 1 2-2 4 4 0 0 1-4 4 6 6 0 0 1-6-6M12 12a6 6 0 0 1 6 6M12 4a8 8 0 0 1 8 8"/>',
 '🏊': '<circle cx="16" cy="6" r="2"/><path d="M4 12l5-3 4 3 4-2M2 17c2 0 2-1 4-1s2 1 4 1 2-1 4-1 2 1 4 1 2-1 4-1M2 21c2 0 2-1 4-1s2 1 4 1 2-1 4-1 2 1 4 1 2-1 4-1"/>',
 '➖': '<path d="M5 12h14"/>',
 '🪑': '<path d="M7 3v18M7 12h10v9M7 12V3h9v9M17 16H7"/>',
 '💎': '<path d="M6 3h12l4 6-10 12L2 9zM2 9h20M9 3L7 9l5 12 5-12-2-6"/>',
 '🤔': '<path d="M9 9a3 3 0 1 1 4 2.8c-.7.3-1 .9-1 1.7V15M12 18.5h.01"/><circle cx="12" cy="12" r="9.5"/>',
 '💍': '<circle cx="12" cy="15" r="6"/><path d="M9 6l3-3 3 3-3 3z"/>',
 '🪛': '<path d="M14 3l7 7-3 3-7-7zM11 6L3 18l3 3 12-8M8 13l3 3"/>',
 '🍾': '<path d="M10 2h4v5l2 3v12H8V10l2-3zM8 14h8"/>',
 '🍂': '<path d="M5 19C5 10 10 5 19 5c0 9-5 14-14 14zM5 19l8-8M3 21l2-2"/>',
 '🔄': '<path d="M20 11a8 8 0 0 0-14.5-4.5M4 4v4h4M4 13a8 8 0 0 0 14.5 4.5M20 20v-4h-4"/>',
 '🥇': '<circle cx="12" cy="15" r="6" fill="#fcd34d" stroke="#b45309"/><path d="M8 3l4 6 4-6" stroke="#b45309"/>',
}

def en_chemins(svg):
    out=[]
    for m in re.finditer(r'<(\w+)([^>]*)/>', svg):
        tag, at = m.group(1), dict(re.findall(r'([\w-]+)="([^"]*)"', m.group(2)))
        fill = at.get('fill') if at.get('fill') not in (None,'none') else None
        g = lambda k: float(at.get(k,0))
        if tag=='path': d=at['d']
        elif tag=='circle': cx,cy,r=g('cx'),g('cy'),g('r'); d=f'M{cx-r} {cy}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0'
        elif tag=='ellipse': cx,cy,rx,ry=g('cx'),g('cy'),g('rx'),g('ry'); d=f'M{cx-rx} {cy}a{rx} {ry} 0 1 0 {2*rx} 0a{rx} {ry} 0 1 0 {-2*rx} 0'
        elif tag=='rect':
            x,y,w,h,r=g('x'),g('y'),g('width'),g('height'),g('rx'); d=f'M{x+r} {y}h{w-2*r}a{r} {r} 0 0 1 {r} {r}v{h-2*r}a{r} {r} 0 0 1 {-r} {r}h{-(w-2*r)}a{r} {r} 0 0 1 {-r} {-r}v{-(h-2*r)}a{r} {r} 0 0 1 {r} {-r}z'
        else: continue
        out.append([d, fill, at.get('stroke')])
    return out

# 3) emojis dans les content CSS : seul → image SVG, devant un texte → retiré
import urllib.parse
def _css_url(m):
    k = m.group(2)
    if k not in P: return m.group(0)
    reg = m.string[m.end():m.string.find('}', m.end())]
    fz = re.search(r'font-size:\s*([\d.]+)px', reg); taille = round(float(fz.group(1))*1.1) if fz else 15
    svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="'+str(taille)+'" height="'+str(taille)+'" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">' + P[k] + '</svg>'
    return 'content: url("data:image/svg+xml,' + urllib.parse.quote(svg, safe=' =:/"') .replace('"', "'") + '")'
s = re.sub(r"content:\s*(['\"])(" + EMO + r")️?\1", _css_url, s)
s = re.sub(r"content:\s*(['\"])" + EMO + r"️?\s+", r"content: \1", s)
PC = {k: en_chemins(v) for k,v in P.items()}
JS = '''<script id="pictos-js">
/* Remplace à l'affichage les emojis restants par des pictogrammes dessinés (texte, SVG, canvas). */
(function(){ const P=%s; const PC=%s; const RX=/(%s)\\uFE0F?/gu; const NS='http://www.w3.org/2000/svg';
 const svgStr=(k,col)=>'<svg xmlns="'+NS+'" viewBox="0 0 24 24" width="1em" height="1em" fill="none" stroke="'+(col||'currentColor')+'" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:-0.15em">'+P[k]+'</svg>';
 function textes(root){ const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT); const L=[]; let n; while(n=w.nextNode()){ RX.lastIndex=0; if(RX.test(n.nodeValue)) L.push(n); }
  L.forEach(n=>{ const par=n.parentNode; if(!par||par.nodeName==='SCRIPT'||par.nodeName==='STYLE') return;
   if(par.namespaceURI===NS&&par.nodeName.toLowerCase()==='text'){ const k=(RX.lastIndex=0,[...n.nodeValue.matchAll(RX)])[0][1], fs=parseFloat(par.getAttribute('font-size')||16), x=parseFloat(par.getAttribute('x')||0), y=parseFloat(par.getAttribute('y')||0), col=par.getAttribute('fill');
    const g=document.createElementNS(NS,'g'); g.setAttribute('transform','translate('+(x-fs/2)+','+(y-fs*0.85)+') scale('+(fs/24)+')'); g.setAttribute('fill','none'); g.setAttribute('stroke',col||'currentColor'); g.setAttribute('stroke-width','2'); g.setAttribute('stroke-linecap','round'); g.setAttribute('stroke-linejoin','round');
    const tmp=document.createElementNS(NS,'svg'); tmp.innerHTML=P[k]; while(tmp.firstChild) g.appendChild(tmp.firstChild); par.replaceWith(g); return; }
   const span=document.createElement('span'); span.innerHTML=n.nodeValue.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'})[c]).replace(RX,(m,k)=>svgStr(k)); n.replaceWith(...span.childNodes); }); }
 const C=CanvasRenderingContext2D.prototype, ft=C.fillText;
 function dessine(ctx,k,x,y,fs){ ctx.save(); ctx.translate(x,y); ctx.scale(fs/24,fs/24); ctx.lineCap='round'; ctx.lineJoin='round';
  PC[k].forEach(([d,fill,st])=>{ const p=new Path2D(d); if(fill){ ctx.fillStyle=fill; ctx.fill(p); } else { ctx.strokeStyle='rgba(11,18,32,.85)'; ctx.lineWidth=4.2; ctx.stroke(p); ctx.strokeStyle='#ffffff'; ctx.lineWidth=2; ctx.stroke(p); } }); ctx.restore(); }
 C.fillText=function(t,x,y,mw){ t=String(t); RX.lastIndex=0; if(!RX.test(t)) return ft.call(this,t,x,y,mw); const m=/([\\d.]+)px/.exec(this.font||''), fs=m?parseFloat(m[1]):16; RX.lastIndex=0; const ks=[...t.matchAll(RX)].map(a=>a[1]); const reste=t.replace(RX,'').trim();
  const al=this.textAlign; let x0=al==='center'?x-fs*ks.length/2:(al==='right'||al==='end'?x-fs*ks.length:x);
  const tb=this.textBaseline, y0=tb==='middle'?y-fs/2:(tb==='top'||tb==='hanging'?y:(tb==='bottom'||tb==='ideographic'?y-fs:y-fs*0.85)); ks.forEach((k,i)=>dessine(this,k,x0+i*fs,y0,fs));
  if(reste) ft.call(this,reste,al==='center'?x:x+fs*ks.length+4,y,mw); };
 const go=()=>{ textes(document.body); new MutationObserver(ms=>ms.forEach(m=>m.addedNodes.forEach(n=>{ if(n.nodeType===3&&n.parentNode) textes(n.parentNode); else if(n.nodeType===1) textes(n); }))).observe(document.body,{childList:true,subtree:true,characterData:false}); };
 document.readyState==='loading'?document.addEventListener('DOMContentLoaded',go):go();
})();
</script>
''' % (json.dumps(P, ensure_ascii=False), json.dumps(PC), '|'.join(re.escape(k) for k in sorted(P, key=len, reverse=True)))
s = re.sub(r'<script id="pictos-js">.*?</script>\n?', '', s, flags=re.S)
s = s.replace('</head>', JS + '</head>', 1)
open(f, 'w', encoding='utf-8').write(s)
reste = sorted(set(m.group(0) for m in re.finditer(EMO + VS, re.sub(r'<script id="pictos-js">.*?</script>', '', s, flags=re.S))))
print('ok', f, 'emojis restants (gérés par les pictogrammes) :', ''.join(reste))
