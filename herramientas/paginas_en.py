"""Contenido de la versión en inglés (Six Stars). Lo usa herramientas/generar_en.py.

MAPA: ruta de la página en español -> ruta de su equivalente en inglés (para hreflang y el selector ES/EN).
ARTICULOS: una entrada por artículo. Campos:
  es, en: rutas; title (<title>), h1, desc (meta description), chip (clase, etiqueta),
  answer (respuesta corta), body (HTML), sources [(url, texto)], related [rutas en inglés].
Reglas: nada sin fuente, etiquetas de certeza traducidas, fuentes en inglés cuando existen.
"""

SECCIONES_EN = {
    "questions": dict(es="preguntas", name="Questions",
                      h1="GTA 6 questions: how the game works",
                      lead="Straight answers about how GTA 6 plays: missions, saving, cheats, endings and more.",
                      title="GTA 6 Questions: How the Game Works | Six Stars",
                      desc="Short, sourced answers to common GTA 6 questions: replaying missions, saving, cheats, endings, first-person mode, co-op and more."),
    "money": dict(es="dinero", name="Money & Cars",
                  h1="GTA 6 money and cars: earn it, bank it, keep it",
                  lead="How to make money early, where to keep it and how to hold on to the cars you steal.",
                  title="GTA 6 Money and Cars Guides | Six Stars",
                  desc="How to make money fast in GTA 6, how the BuckMe bank works, how to keep stolen cars and which car is fastest so far."),
    "issues": dict(es="problemas", name="Fixes",
                   h1="GTA 6 fixes: errors, download size and consoles",
                   lead="Launch problems, download size, physical copies and how each console runs the game.",
                   title="GTA 6 Fixes, Errors and Download Size | Six Stars",
                   desc="What to do when GTA 6 won't load, how big the download is, PSN outages, PS5 Pro vs Xbox and whether it runs on PS4 or Xbox One."),
    "pc-online": dict(es="novedades", name="PC & Online",
                      h1="GTA 6 on PC, GTA 6 Online, GTA+ and editions",
                      lead="What is known about a PC version, online multiplayer, GTA+, prices, patches and mods.",
                      title="GTA 6 PC, Online, GTA+ and Editions | Six Stars",
                      desc="Is GTA 6 coming to PC? Does it have online? What GTA+ includes, Standard vs Ultimate pricing, the latest patch notes and Rockstar's mod rules."),
    "leonida": dict(es="lugares", name="Leonida",
                    h1="GTA 6 map, characters and radio",
                    lead="The state of Leonida, its regions, the two protagonists and the radio stations Rockstar has revealed.",
                    title="GTA 6 Map, Characters and Radio | Six Stars",
                    desc="The six regions of Leonida, who Jason Duval and Lucia Caminos are, and the GTA 6 radio stations Rockstar has officially revealed."),
}

DEC04 = ("2026-12-04", "Reviewed December 4, 2026")
DEC16 = ("2026-12-16", "Reviewed December 16, 2026")
DEC31 = ("2026-12-31", "Reviewed December 31, 2026")
OK = ("ok", "Per cited sources")
PART = ("warn", "Partly confirmed")
ONE = ("warn", "Single source")
VAR = ("warn", "Figure may change")
EST = ("warn", "Rough estimate")

TK = "https://kotaku.com/grand-theft-auto-6-the-kotaku-review-2000757842"
PSQ = "https://www.pushsquare.com/reviews/ps5/grand-theft-auto-6"
RS_ED = "https://support.rockstargames.com/articles/4QfG4FmZCf5W1gS8jy4UVT/grand-theft-auto-vi-platform-editions-and-versions"
RS_INST = "https://support.rockstargames.com/articles/M6h7B5fJZMwG1dnzQkt4Z/grand-theft-auto-vi-installation-requirements"
RS_TIMES = "https://support.rockstargames.com/articles/29jV3Cv2cCgvwM1XgtMO5o/grand-theft-auto-vi-regional-pre-load-and-release-times-on-playstation-5-and-xbox-series-x-or-s"
NW_LAUNCH = "https://www.rockstargames.com/newswire/article/39akk424a9oo53/grand-theft-auto-vi-now-available"
VANDAL_LIVE = "https://vandal.elespanol.com/noticia/2026322031/gta-6-en-directo-ltimas-noticias-reacciones-y-todo-sobre-el-lanzamiento-del-juego-de-rockstar/"
FORBES = "https://www.forbes.com/sites/erikkain/2026/11/16/gta-6-release-date-time-ps5-xbox-series-x-download-size-day-one-update/"

ARTICULOS = [
# ---------------------------------------------------------------- QUESTIONS
dict(es="preguntas/repetir-misiones.html", en="questions/replay-missions.html",
 title="Can You Replay Missions in GTA 6? No, but You Can Go Back",
 h1="Can you replay missions in GTA 6?",
 desc="You can't replay story missions in GTA 6. What you can redo (heists, races) and how to go back using a manual save made beforehand.",
 chip=OK,
 answer="No, you can't replay missions in GTA 6: once a story mission is complete, no menu lets you start it again (as of December 19, 2026). The only way back is to load a manual save made before it.",
 body="""<p>This is one of the biggest surprises for GTA V players, who could replay any mission from the pause menu to chase better scores. GamesRadar, Vandal (citing Eurogamer) and Video Games Chronicle all report that GTA 6 has no mission replay, and Rockstar hasn't said anything official about adding it.</p>
<h2>What you can and can't repeat</h2>
<table>
<thead><tr><th>Activity</th><th>Repeatable?</th><th>According to</th></tr></thead>
<tbody>
<tr><td>Completed story missions</td><td>No: no replay option and no mission select after the ending</td><td>GamesRadar, PlayNews</td></tr>
<tr><td>Races, stunts, pool and other activities</td><td>Yes</td><td>Video Games Chronicle</td></tr>
<tr><td>Shop and bank robberies</td><td>Yes, but the location is greyed out on the map until time passes</td><td>Video Games Chronicle</td></tr>
<tr><td>A mission in progress that's going badly</td><td>Yes: open the menu and pick Retry or Start Over (your saves are untouched)</td><td>PlayNews</td></tr>
</tbody>
</table>
<h2>What happened to gold medals?</h2>
<p>GTA 6 drops per-mission Gold Medal objectives, according to GTABase. GamesRadar says the old skill challenges now live in their own section of the Progress menu, are much broader, and are mainly used to unlock <a href="cheats.html">cheats</a> after you finish the story.</p>
<h2>How to go back to a mission, step by step</h2>
<ol>
<li>Before a big mission, or one with choices, save manually to a fresh slot. GTA 6 has 15 manual slots, according to GamesRadar and Vandal.</li>
<li>Don't overwrite it. Autosave overwrites the previous one, so it won't get you back, according to PlayNews.</li>
<li>When you want to relive that moment, load the slot from the menu. You'll lose what you did since in that save, so keep another slot with your current progress.</li>
</ol>
<p>More detail in <a href="how-to-save.html">how saving and autosave work</a>.</p>
<h2>Why it works this way</h2>
<p>Rockstar hasn't explained it. Video Games Chronicle suggests it's so story choices, like who lives or dies, carry weight (the outlet's opinion, not an official statement). If you want to see other paths, check <a href="endings-choices.html">how many endings GTA 6 has</a> and the <a href="chapter-1-missions.html">missions by chapter</a>, including the four optional ones you can miss.</p>
<p class="note">If Rockstar adds mission replay in an update, we'll update this page. Last checked: December 19, 2026.</p>""",
 sources=[("https://www.gamesradar.com/games/grand-theft-auto/gta-6-replay-missions-how-to/", "GamesRadar: Can you replay missions in GTA 6?"),
          ("https://www.videogameschronicle.com/guide/can-you-replay-missions-in-gta-6/", "Video Games Chronicle: Can you replay missions in GTA 6? (Nov 18, 2026)"),
          ("https://www.playnews.gg/en/guides/replaying-a-mission-in-gta-6-is-it-possible-and-how-do-you-do-it", "PlayNews: Replaying a mission in GTA 6"),
          ("https://www.gtabase.com/gta-6/missions/", "GTABase: GTA 6 story missions list"),
          ("https://vandal.elespanol.com/noticia/2026322036/gta-6-cambia-un-aspecto-clave-respecto-a-gta-5-la-nueva-entrega-de-la-saga-no-permite-rejugar-misiones/", "Vandal (Spanish): GTA 6 doesn't let you replay missions, citing Eurogamer")],
 reviewed=("2026-12-19", "Reviewed December 19, 2026"),
 related=["questions/how-to-save.html", "questions/endings-choices.html", "questions/chapter-1-missions.html"]),

dict(es="preguntas/cambiar-jason-lucia.html", en="questions/switch-characters.html",
 title="How to Switch Between Jason and Lucia in GTA 6 (and When It Unlocks)",
 h1="How do you switch between Jason and Lucia in GTA 6?",
 desc="Free switching between Jason and Lucia unlocks around Chapters 2 and 3. How to switch, and when the game won't let you.",
 chip=PART,
 answer="Not at first. Free switching between Jason and Lucia unlocks somewhere around Chapters 2 and 3 (guides disagree on the exact point). Until then, the story decides who you play.",
 body="""<p>You can't swap at the start. VGC and GamesRadar say you first take Lucia into the open world after Chapter 1 and that free switching turns on at a set point in Chapter 2. Spanish outlet 3DJuegos instead places it in Chapter 3, after a Chapter 2 played only as Lucia. Either way, it arrives early in the story.</p>
<h2>How to switch</h2>
<p>It's on the d-pad, but guides describe the input differently: VGC says press right on the d-pad, while GamesRadar says hold right and press R1 (RB on Xbox). Check the controls menu in your own game.</p>
<h2>When you can't switch</h2>
<ul>
<li>If the other character is busy (for example, riding in a RydeMe), their portrait is grayed out.</li>
<li>Missions marked with a J or an L on the map can only be played by that character.</li>
<li>When you're together, your partner can drive, cover you during robberies or head off on their own.</li>
</ul>
<p>Kotaku adds that your partner's life carries on off-screen while you aren't controlling them.</p>""",
 sources=[("https://www.videogameschronicle.com/guide/how-to-change-characters-in-gta-6/", "VGC: How to change characters in GTA 6"),
          ("https://www.gamesradar.com/games/grand-theft-auto/gta-6-switch-characters-command/", "GamesRadar: How to switch characters in GTA 6"),
          (TK, "Kotaku: Grand Theft Auto 6 review"),
          ("https://www.3djuegos.com/juegos/grand-theft-auto-vi/analisis/analisis-gta-vi-videojuego-perfecto", "3DJuegos (Spanish): GTA VI review")],
 related=["questions/endings-choices.html", "leonida/characters.html", "questions/co-op.html"]),

dict(es="preguntas/cuanto-dura.html", en="questions/how-long-to-beat.html",
 title="How Long Is GTA 6? Story Length and 100% Completion Time",
 h1="How long is GTA 6?",
 desc="How long is GTA 6? About 65 hours for the story per Vandal, 50 to 80 per others, and 100 to 200 hours for 100% completion. Sourced.",
 chip=EST,
 answer="GTA 6 takes 50 to 80 hours for the main story alone (about 65 per Vandal, in a normal playthrough) and roughly 100 to 200 hours for 100% completion. These are early figures from the weeks after the Nov 19, 2026 launch and will shift as more players finish.",
 body="""<h2>What Rockstar said</h2>
<p>Rob Nelson of Rockstar North told The New York Times that a full run of the main story took him about 80 hours, roughly double GTA V. He was describing a playthrough during development in February, as reported by Spanish outlet Vandal in August 2026, so the final game may differ.</p>
<h2>What reviewers measured</h2>
<ul>
<li><strong>Push Square:</strong> a roughly 60-hour storyline that will likely take the average player around 80 hours. The reviewer played over 150 hours.</li>
<li><strong>Kotaku:</strong> 152 hours played, main campaign finished and two endings seen.</li>
<li><strong>3DJuegos (Spanish):</strong> about 55 hours if you stick to the story.</li>
<li><strong>MeriStation (Spanish), via Demócrata:</strong> 70 hours for the five chapters and 95 story missions, including some exploration; about 50 hours for the campaign alone.</li>
</ul>
<h2>What about 100%?</h2>
<p>Estimates for completing everything vary a lot. MeriStation (Spanish) took about 70 hours for its five chapters and 95 missions and puts 100% at about 200 hours; the same summary on Demócrata gives about 50 hours for the campaign alone. Vandal (Nov 18, 2026) gives no 100% figure, only “tens and tens of hours” of extra content.</p>
<p><span class="chip warn">Unconfirmed</span> A roundup by Arkaia Corp (Nov 25, 2026) quotes HowLongToBeat averages, with few playthroughs logged: about 49 hours story only, about 70 with extras and about 100 at 100%, plus about 200 hours for the Platinum per PowerPyx. Treat them as third-party data that will move. Push Square's “up to 300 hours or more” is a single reviewer's estimate and depends on whether you use guides.</p>
<h2>Summary by play style</h2>
<table><thead><tr><th>Play style</th><th>Approx. hours</th><th>Source</th></tr></thead><tbody>
<tr><td>Story only, direct</td><td>50-55</td><td>3DJuegos, Demócrata/MeriStation</td></tr>
<tr><td>Story at a normal pace</td><td>60-65</td><td>Vandal (65), Push Square (60)</td></tr>
<tr><td>Story plus plot side missions</td><td>80</td><td>Rob Nelson, Rockstar; Push Square</td></tr>
<tr><td>100% (community average)</td><td>100-200</td><td>HowLongToBeat via Arkaia; MeriStation</td></tr>
<tr><td>Everything, with Platinum</td><td>200+</td><td>PowerPyx (via Arkaia), Push Square (up to 300)</td></tr>
</tbody></table>
<h2>How many days will it take?</h2>
<p>Our own arithmetic from the figures above: at 2 hours a day, about 65 hours of story is roughly 33 days and 100 hours is about 50; at 4 hours a day, about 17 and 25. A 200-hour 100% run is about 100 days at 2 hours a day.</p>
<h2>How many missions?</h2>
<p>Rockstar has not published an official total. MeriStation counts 95 missions across five chapters; see the breakdown in <a href="chapter-1-missions.html">how many chapters and missions GTA 6 has</a>.</p>
<p>Worried about missing something? Read up on <a href="endings-choices.html">endings and choices</a>, how to <a href="replay-missions.html">replay missions</a> and what the <a href="trophies-achievements.html">Platinum trophy</a> asks for. You might also want to <a href="switch-characters.html">switch between Jason and Lucia</a>. We'll update the figures when more player data is available.</p>""",
 sources=[("https://vandal.elespanol.com/noticia/2026322026/cuanto-dura-gta-6-esto-es-lo-que-te-llevara-llegar-al-final-de-su-historia-principal-en-una-partida-normal/", "Vandal (Spanish): How long GTA 6 takes in a normal playthrough (Nov 18, 2026)"),
          ("https://arkaiacorp.com/blog/gta-6-cuanto-dura-historia-misiones-100", "Arkaia Corp (Spanish): GTA 6 length (Nov 25, 2026; HowLongToBeat, PowerPyx)"),
          (PSQ, "Push Square: Grand Theft Auto 6 review"),
          (TK, "Kotaku: Grand Theft Auto 6 review"),
          ("https://vandal.elespanol.com/noticia/2026240004/cuanto-durara-gta-6-rockstar-habla-de-la-duracion-de-su-historia-y-apunta-al-doble-de-horas-que-gta-v/", "Vandal (Spanish): Rockstar on GTA 6's story length (Aug 28, 2026)"),
          ("https://www.3djuegos.com/juegos/grand-theft-auto-vi/analisis/analisis-gta-vi-videojuego-perfecto", "3DJuegos (Spanish): GTA VI review"),
          ("https://www.democrata.es/cultura/gta-vi-nota-10-analisis-cuanto-dura-historia/", "Demócrata (Spanish): MeriStation's review, 70 hours and 95 missions")],
 reviewed=("2027-01-01", "Reviewed January 1, 2027"),
 related=["questions/endings-choices.html", "questions/chapter-1-missions.html", "questions/trophies-achievements.html"]),

dict(es="preguntas/guardar-partida.html", en="questions/how-to-save.html",
 reviewed=DEC04,
 title="How to Save in GTA 6: 15 Save Slots and How Autosave Works",
 h1="How do you save your game in GTA 6?",
 desc="GTA 6 has 15 manual save slots plus a separate autosave. How to save, when you can't, and why cheats block saving.",
 chip=OK,
 answer="From the pause menu, almost any time. GamesRadar and Vandal report 15 manual save slots, and GamesRadar adds a separate autosave slot. Rockstar hasn't detailed this itself in what we've checked.",
 body="""<h2>How to save</h2>
<ol>
<li>Press Start to open the game menu.</li>
<li>Select <strong>Game</strong>.</li>
<li>Pick a slot.</li>
<li>Choose <strong>Save Game</strong>.</li>
</ol>
<p>That's the process as described by GamesRadar. You can overwrite or load any of the 15 manual slots.</p>
<h2>How autosave works</h2>
<p>GamesRadar describes a separate, 16th slot reserved for autosave. It's overwritten after missions, when you're Wasted or Busted, and after major open-world encounters.</p>
<h2>When you can't save</h2>
<ul>
<li><strong>During a mission:</strong> you rely on autosave, though you can restart from the beginning or a checkpoint.</li>
<li><strong>Right after a call or objective:</strong> if free roam won't let you save, leave the building or vehicle and try again.</li>
<li><strong>With cheats on:</strong> GamesRadar, PowerPyx and Vandal all say any cheat disables saving until you quit and reload.</li>
</ul>
<p>There's also no in-game quit option, per GamesRadar: if you close the app from the console home screen without saving, you're back to your last autosave.</p>
<h2>Tip</h2>
<p>Since you <a href="replay-missions.html">can't replay missions</a>, keep one slot for your main run and save to a new one before any mission with a choice.</p>
<h2>Autosave bugs, now fixed</h2>
<ul>
<li><strong>November 23:</strong> update 01.002.002 fixes the game not autosaving correctly.</li>
<li><strong>November 30:</strong> 01.003.000 removes the "unable to autosave" warning that appeared for no reason.</li>
</ul>
<p>Both are in Rockstar's official notes. Still, keep a manual save in another slot before big missions. Details in <a href="../pc-online/patch-notes-updates.html">GTA 6 patch notes</a>.</p>""",
 sources=[("https://www.gamesradar.com/games/grand-theft-auto/gta-6-how-to-save/", "GamesRadar: How to save your game in GTA 6"),
          ("https://www.pcgamer.com/games/grand-theft-auto/gta-6-save-game/", "PC Gamer: Saving in GTA 6"),
          ("https://www.powerpyx.com/gta-6-all-cheats/", "PowerPyx: cheats disable trophies and saving"),
          ("https://vandal.elespanol.com/noticia/2026322036/gta-6-cambia-un-aspecto-clave-respecto-a-gta-5-la-nueva-entrega-de-la-saga-no-permite-rejugar-misiones/", "Vandal (Spanish): no mission replay, 15 save slots"),
          ("https://support.rockstargames.com/articles/sN5pEdFYZdlvijKXd6xpJ/grand-theft-auto-vi-launch-updates-ps5-xbox-series-x-or-s", "Rockstar Support: November 23, 2026 update (autosave)"),
          ("https://support.rockstargames.com/articles/2Xfk96a8GyQSMKFrogTzNL/gtavi-title-update-930-087-001-notes-ps5-xbox-series-x-or-s", "Rockstar Support: Title Update 930.087.001 (autosave warning)")],
 related=["questions/replay-missions.html", "questions/cheats.html", "questions/endings-choices.html"]),

dict(es="preguntas/comprar-casas.html", en="questions/buy-houses.html",
 title="Can You Buy Houses in GTA 6? Homes, Garages, Businesses",
 h1="Can you buy houses or businesses in GTA 6?",
 desc="Can you buy houses in GTA 6? Not confirmed: homes come with the story, garages can be bought, and buyable businesses are unconfirmed.",
 reviewed=("2026-12-05", "Reviewed December 5, 2026"),
 chip=PART,
 answer="Based on what's been published so far, you can't buy houses in GTA 6: the homes we know about come with the story. What you can buy is garages, and buyable businesses are unconfirmed.",
 body="""<h2>In short</h2>
<ul>
<li><strong>Houses:</strong> no confirmation they can be bought. They come with the story (VICE, Push Square).</li>
<li><strong>Garages:</strong> yes, you can buy them for more than 3 vehicles (PC Games, citing Famitsu).</li>
<li><strong>Businesses:</strong> unconfirmed. <span class="chip warn">Unconfirmed</span></li>
<li><strong>GTA+:</strong> includes a Crosstown garage with an armory (Vandal). See <a href="../pc-online/gta-plus.html">what GTA+ includes</a>.</li>
</ul>
<h2>Homes</h2>
<p>The homes we know about come with the story. Jason, for example, lives rent-free in one of Brian Heder's properties in the Leonida Keys in exchange for helping with local shakedowns, according to VICE, which also says Rockstar hasn't confirmed whether houses can be bought. Push Square mentions a beach house and the pair's Vice City penthouse.</p>
<p>At a safehouse you can grab something from the fridge, trim or shave your hair (a new style needs a barber or salon) and switch characters when the story allows it, per VICE.</p>
<h2>Garages</h2>
<p>You start with room for just three personal vehicles and can buy garages for more space, according to German site PC Games in a pre-launch article citing a Famitsu interview with Rockstar. More in <a href="../money/keep-cars-garages.html">how to keep a car</a>. Wondering whether money is lost on death? See <a href="../money/buckme-bank.html">BuckMe bank and savings</a>.</p>
<h2>What about businesses?</h2>
<p>We haven't found a reliable post-launch source confirming businesses you can buy. GTA+ members get a Crosstown garage with an armory and a place to sell stolen goods, according to Vandal's launch coverage (see <a href="../pc-online/gta-plus.html">what GTA+ includes</a>).</p>
<p class="note">Still unconfirmed by reliable sources: whether houses or businesses can be bought. We'll update this page as soon as that changes.</p>""",
 sources=[("https://www.vice.com/en/article/gta-6-can-you-buy-a-house-safehouses/", "VICE: Can you buy a house in GTA 6? (Nov 17, 2026)"),
          (PSQ, "Push Square: Grand Theft Auto 6 review"),
          ("https://www.pcgames.de/GTA-6-Spiel-55239/News/Garage-Diebstahl-Autos-Fahrzeuge-1553128/", "PC Games (German): garages and vehicles in GTA 6 (Sept 8, 2026)"),
          (VANDAL_LIVE, "Vandal (Spanish): GTA 6 launch live coverage")],
 related=["money/keep-cars-garages.html", "money/buckme-bank.html", "pc-online/gta-plus.html"]),

dict(es="preguntas/trucos.html", en="questions/cheats.html",
 title="GTA 6 Cheats for PS5 and Xbox: How to Unlock and Enter Them",
 h1="Does GTA 6 have cheats? How to unlock them",
 desc="GTA 6 has 61 cheats, but they only unlock after you beat the story. How to enter them and what they turn off.",
 chip=OK,
 answer="Yes, 61 of them, with the same inputs on PS5 and Xbox. But they only work after you beat the main story, and most also require completing a challenge.",
 body="""<p>This is the big change from earlier GTA games: cheats aren't available from the start. PowerPyx, Red Bull and Vandal all say they unlock after you complete the main story, and most also need a specific challenge (Progress menu &gt; Cheats). Enter a code before that and nothing happens.</p>
<h2>How to enter a cheat</h2>
<ol>
<li>Press up on the d-pad to pull out your phone.</li>
<li>Hold L1 and press R1 (on Xbox, hold LB and press RB).</li>
<li>Enter the cheat's d-pad sequence.</li>
</ol>
<h2>What you give up</h2>
<ul>
<li>Trophies and achievements are disabled.</li>
<li>Saving is disabled until you quit and reload (see <a href="how-to-save.html">how to save</a>).</li>
</ul>
<p>The 61 figure is the number of cheats; many of the actual codes were still undiscovered on launch day. We'll only list codes once reliable sources confirm them.</p>""",
 sources=[("https://www.powerpyx.com/gta-6-all-cheats/", "PowerPyx: All GTA 6 cheats (Nov 18, 2026)"),
          ("https://www.redbull.com/int-en/gta-6-cheat-codes", "Red Bull: GTA 6 cheat codes (Nov 18, 2026)"),
          ("https://vandal.elespanol.com/guias/guia-grand-theft-auto-vi-trucos-consejos-y-secretos/trucos", "Vandal (Spanish): GTA 6 cheats guide")],
 related=["questions/trophies-achievements.html", "questions/how-to-save.html", "questions/replay-missions.html"]),

dict(es="preguntas/primera-persona.html", en="questions/first-person-mode.html",
 reviewed=("2026-12-16", "Reviewed December 16, 2026"),
 title="Does GTA 6 Have a First-Person Mode? No (December 2026)",
 h1="Does GTA 6 have a first-person mode?",
 desc="GTA 6 has no first-person mode as of December 2026: only when aiming certain weapons. What happened to the phone glitch and whether it's coming.",
 chip=OK,
 answer="No. As of December 16, 2026, GTA 6 has no first-person mode and Rockstar hasn't announced one. You only switch to first person while aiming certain weapons. The phone glitch that enabled it was patched on November 30.",
 body="""<p>GTA V lets you play the whole game in first person on its newer versions. GTA 6 doesn't. Rob Nelson of Rockstar North said so in an interview with YouTuber Davy Jones, as reported by VICE before release.</p>
<p>What you do get is a first-person perspective while aiming with certain weapons.</p>
<h2>The phone glitch (patched)</h2>
<p>In the first weeks, players found that using the in-game phone inside a vehicle with a certain button combination locked the camera in first person. You could drive, walk and shoot that way; getting back to third person meant reloading a save (Dexerto, Nov 30, 2026).</p>
<p>The November 30 update removed it. Its official notes say it fixed "an issue that resulted in the player being stuck in a first-person view after using the in-game phone."</p>
<p>Hours later another method went around. Per Notebookcheck, it needs a full garage, a personal car "and some luck" (Dec 1, 2026). <strong>Unconfirmed:</strong> we haven't found a second source with the steps, and Rockstar can patch it again at any time. If you try it, save first: it's a bug, not an option.</p>
<h2>Will it come later?</h2>
<p>Nothing has been announced. After the patch, many players asked for an official mode, according to Dexerto, but Rockstar hasn't commented. In GTA V, first-person mode arrived with the PS4 and Xbox One release in November 2014, more than a year after the original 2013 launch, but that guarantees nothing for GTA 6. We'll track any change in the <a href="../pc-online/patch-notes-updates.html">patch notes</a>.</p>
<h2>Related</h2>
<ul>
<li>How switching works: <a href="switch-characters.html">switching between Jason and Lucia</a>.</li>
<li>What looks best on each console: <a href="../issues/ps5-pro-vs-ps5-vs-xbox.html">PS5 Pro, PS5 and Xbox Series</a>.</li>
</ul>""",
 sources=[("https://www.vice.com/en/article/will-gta-6-have-first-person-mode/", "VICE: Will GTA 6 have a first-person mode? (Aug 28, 2026)"),
          ("https://www.dexerto.com/gaming/gta-6-players-demand-first-person-mode-after-rockstar-patches-out-glitch-to-access-it-3432167/", "Dexerto: players demand first-person mode after the patch (Nov 30, 2026)"),
          ("https://www.notebookcheck.net/GTA-6-first-person-mode-is-back-just-a-few-hours-after-the-fix.1464576.0.html", "Notebookcheck: first-person mode is back hours after the fix (Dec 1, 2026)")],
 related=["issues/ps5-pro-vs-ps5-vs-xbox.html", "questions/switch-characters.html", "pc-online/gta-6-pc.html"]),

dict(es="preguntas/finales-decisiones.html", en="questions/endings-choices.html",
 reviewed=("2026-12-14", "Reviewed December 14, 2026"),
 title="How Many Endings Does GTA 6 Have? What's Confirmed",
 h1="How many endings does GTA 6 have?",
 desc="How many endings does GTA 6 have? More than one and your choices matter, but the number isn't confirmed: Kotaku saw two, other sites say six or more.",
 chip=PART,
 answer="More than one, and your choices matter, but the exact number of GTA 6 endings isn't confirmed. Kotaku saw two; other sites report six or more (as of Dec 14, 2026).",
 body="""<h2>What's confirmed</h2>
<p>There is more than one ending: Kotaku saw two in its review. Jason and Lucia's relationship can be platonic or romantic depending on your choices, also per Kotaku. Push Square cautions that some decisions feel more like an illusion than something truly meaningful.</p>
<h2>So how many are there? Sites disagree</h2>
<p>Rockstar hasn't published a number. The sources don't match:</p>
<ul>
<li><strong>Two:</strong> what Kotaku saw in its review (Nov 18, 2026).</li>
<li><strong>Six or more:</strong> per SVG (Nov 26, 2026), players have already found at least six and there may be more.</li>
<li><strong>About eight, up to fourteen counting branches:</strong> per Vida Extra (Dec 10, 2026).</li>
</ul>
<p><span class="chip warn">Unconfirmed</span> The SVG and Vida Extra figures each come from a single source and we couldn't check them against Rockstar. Until Rockstar says otherwise, stick with &ldquo;more than one&rdquo;.</p>
<h2>What decides the ending, according to those sites</h2>
<p>SVG and Vida Extra agree it depends on several things at once, not one single choice. None of this is confirmed by Rockstar, so treat it as a guide:</p>
<ul>
<li>The decisions you make through the story and in the final missions.</li>
<li>Jason and Lucia's relationship.</li>
<li>The money in your BuckMe savings, which would affect the final scene (<a href="../money/buckme-bank.html">how the savings work</a>).</li>
<li>Your wanted level, per Vida Extra (<a href="lose-wanted-level.html">how to lower your wanted level</a>).</li>
</ul>
<h2>An early example</h2>
<p>Early on you can decorate the beach house. It's optional, and according to Push Square, finishing it in time brings the couple closer, while skipping it means Lucia notices you didn't go the extra mile. It isn't clear whether it can be missed for good.</p>
<h2>Can you redo an ending?</h2>
<p>No source explains it. What we do know is that <a href="replay-missions.html">missions can't be replayed</a>.</p>
<h2>How to protect your run</h2>
<p>Save to a new slot before any mission with a choice, and especially before the final missions. SVG suggests keeping several saves to try different endings. It's the only safe way to try the other option (<a href="how-to-save.html">how saving works</a>).</p>
<p class="note">Still unconfirmed: the exact number of endings and whether you can redo an ending from the same save.</p>""",
 sources=[(TK, "Kotaku: Grand Theft Auto 6 review (Nov 18, 2026)"),
          (PSQ, "Push Square: Grand Theft Auto 6 review"),
          ("https://www.svg.com/2325206/gta-6-how-many-endings/", "SVG: How many endings does GTA 6 have? (Nov 26, 2026)"),
          ("https://www.vidaextra.com/accion/gta-6-todos-finales-disponibles-juego-rockstar-como-conseguirlos", "Vida Extra: GTA 6 endings (Dec 10, 2026)")],
 related=["questions/how-to-save.html", "questions/how-long-to-beat.html", "leonida/characters.html"]),

dict(es="preguntas/idioma-espanol.html", en="questions/languages.html",
 reviewed=("2026-12-27", "Reviewed December 27, 2026"),
 title="Is GTA 6 in Spanish? Text yes, voices English only",
 h1="Is GTA 6 in Spanish?",
 desc="Is GTA 6 in Spanish? Yes for text and subtitles (Spain and Mexico), but voices are English only, with no dub. What the PlayStation and Xbox listings show.",
 chip=OK,
 answer="Yes for text and subtitles (Spanish for Spain and for Mexico), but not for voices: there is no Spanish dub and the characters speak English.",
 body="""<p>If you searched "GTA 6 in Spanish": you can play the whole game reading Spanish (Spain or Mexico), but not hear it in Spanish. GTA 6 sticks with series tradition: no dubbed versions. The PlayStation Store lists the voice language as English only.</p>
<h2>What is in Spanish and what isn't</h2>
<ul>
<li><strong>Text and subtitles:</strong> yes, in Spanish (Spain) and Spanish (Mexico). The PlayStation Store lists 12 screen languages, including both; the Xbox Store says 13 languages are supported, without naming them.</li>
<li><strong>Character voices:</strong> no, English only. There is no Spanish or Latin American dub.</li>
</ul>
<p>Spanish outlet Vandal, reading the store listing back in June, reported the same: English audio only, with Spanish text for Spain and Mexico. Rockstar hasn't announced a dub since; we'll update this page if it does.</p>
<h2>How to set GTA 6 to Spanish</h2>
<ol>
<li>Change the console language (PS5: Settings &gt; System &gt; Language; Xbox: Settings &gt; System &gt; Language &amp; location) to "Español" or "Español (México)".</li>
<li>Launch the game: menus and subtitles should appear in that language. If not, check the language and subtitle options in the game's settings.</li>
<li>Turn subtitles on if you don't see them: voices stay in English.</li>
</ol>
<h2>Why is there no dub?</h2>
<p>According to Rockstar audio lead Alastair MacGregor, the lack of a dub comes down to "time and resources": GTA 6 has around 700,000 lines of dialogue, about 500 hours of linear dialogue (reported by Vida Extra on December 9, 2026, citing Jeuxvideo.com; <span class="chip warn">Unconfirmed</span> at the original source). That article mentions no plan for a dub, only better subtitles.</p>
<h2>What if I want to hear it in Spanish?</h2>
<p>You can't today. The only thing around is unofficial: according to Vandal, two dubbing actors voiced Jason and Lucia in a fan video, which isn't part of the game.</p>
<h2>Tip</h2>
<p>If it's hard to follow dialogue while driving, increase the subtitle size in the game's display or accessibility settings.</p>
<p>Language is the same on every edition. See <a href="../pc-online/price-editions.html">price and editions</a> and whether <a href="play-offline.html">you can play offline</a>.</p>""",
 sources=[("https://www.vidaextra.com/accion/gta-vi-reabre-debate-doblaje-rockstar-tiene-algo-que-decir-no-falta-ganas-cerca-500-horas-dialogos", "Vida Extra (Spanish): Rockstar and the dubbing debate (Dec 9, 2026)"),
          ("https://store.playstation.com/es-es/product/EP1004-PPSA01547_00-GTAVISTANDARD001/", "PlayStation Store listing for GTA VI (Spain)"),
          ("https://www.xbox.com/es-es/games/store/grand-theft-auto-vi/9p3h4968grsm", "Xbox Store listing for GTA VI (Spain)"),
          ("https://vandal.elespanol.com/noticia/1350791241/sin-doblaje-espanol-gta-6-confirma-que-mantiene-la-tradicion-y-solo-llegara-con-voces-en-ingles/", "Vandal (Spanish): GTA 6 keeps English-only voices (June 29, 2026)"),
          ("https://vandal.elespanol.com/noticia/2026294014/asi-sonaria-gta-6-con-voces-en-espanol-dos-actores-de-doblaje-ponen-voz-a-jason-y-lucia-en-un-video-no-oficial/", "Vandal (Spanish): unofficial Spanish voices video")],
 related=["questions/play-offline.html", "pc-online/price-editions.html", "questions/first-person-mode.html"]),

dict(es="preguntas/jugar-sin-internet.html", en="questions/play-offline.html",
 reviewed=DEC04,
 title="Can You Play GTA 6 Offline? Yes — How to Set It Up on PS5 and Xbox",
 h1="Can you play GTA 6 offline?",
 desc="Yes, GTA 6 plays offline once downloaded. How to set up offline play on PS5 and Xbox step by step, the license check, and what doesn't work offline.",
 chip=OK,
 answer="Yes. It's a single-player game and the PlayStation Store lists it as supporting offline play. Turn on Console Sharing and Offline Play on PS5, or set your home Xbox, before you disconnect. You do need internet to download it, even with the physical edition, and for updates.",
 body="""<h2>Playing offline</h2>
<p>The PlayStation Store listing marks GTA 6 as compatible with offline play. The Xbox Store notes that some features may require an internet connection and a Rockstar Games account. The campaign is all there is: GTA 6 has no online mode (see <a href="../pc-online/gta-6-online.html">GTA 6 Online status</a>).</p>
<h2>How to set it up on PS5</h2>
<p>Do this while connected, on the account that bought the game:</p>
<ol>
<li>Go to <strong>Settings › Users and Accounts › Other › Console Sharing and Offline Play</strong>.</li>
<li>Select <strong>Enable</strong>.</li>
<li>Launch GTA 6 once while online to check it starts.</li>
</ol>
<p>According to PlayStation, the setting is on by default on the first PS5 you signed in on, and it can only be active on one console at a time. If someone else plays on your PS5, the owning account needs it turned on for that console.</p>
<h2>How to set it up on Xbox Series X|S</h2>
<ol>
<li>Go to <strong>Settings › Personalization › My home Xbox</strong>.</li>
<li>Select <strong>Make this my home Xbox</strong>.</li>
</ol>
<p>Shacknews notes you can only change your home Xbox five times a year.</p>
<h2>Does it kick you out after an hour offline?</h2>
<p><span class="chip warn">Unconfirmed</span> French site Gamewave reported on November 18, before launch, that its PS5 asked to re-verify the license after about 60 minutes offline. games.gg says an hourly reconnection isn't confirmed, and we haven't seen it in any official source. What Sony did explain, per GTA Boom, is that digital games need one online check after purchase, after which the license becomes permanent. If it happens to you, reconnect briefly and go offline again.</p>
<h2>Downloading requires internet</h2>
<p>The physical edition has no disc: the box contains a download code (see <a href="../issues/physical-edition-no-disc.html">physical edition, no disc</a>). You always download the full game, and Rockstar says it needs up to 212 GB of free space depending on your console (see <a href="../issues/download-size.html">download size</a>). Updates need a connection too, and they're worth installing: the November 30 one fixes a lot (see <a href="../pc-online/patch-notes-updates.html">patch notes</a>).</p>
<h2>What doesn't work offline</h2>
<ul>
<li>Downloading the game and its updates.</li>
<li>Cloud play (Xbox Cloud Gaming), which always needs a connection. See <a href="../issues/ps4-xbox-one.html">GTA 6 on PS4 and Xbox One</a>.</li>
<li>Features that require a Rockstar account, according to the Xbox Store.</li>
</ul>
<h2>If PlayStation Network is down</h2>
<p>With Console Sharing and Offline Play on, you can play even when PSN is down. If it still won't start, check <a href="../issues/not-loading-fixes.html">what to do when GTA 6 won't load</a> and <a href="../issues/psn-down.html">PSN outages</a>.</p>""",
 sources=[("https://store.playstation.com/es-es/product/EP1004-PPSA01547_00-GTAVISTANDARD001/", "PlayStation Store listing for GTA VI (Spain)"),
          ("https://www.xbox.com/es-es/games/store/grand-theft-auto-vi/9p3h4968grsm", "Xbox Store listing for GTA VI (Spain)"),
          ("https://www.playstation.com/en-us/support/account/ps5-console-sharing-offline-play/", "PlayStation: how to turn on PS5 Console Sharing and Offline Play"),
          ("https://www.playstation.com/en-us/support/games/gta-vi-game/", "PlayStation: Grand Theft Auto VI game troubleshooting"),
          ("https://www.shacknews.com/article/151439/how-to-play-gta6-offline", "Shacknews: How to play GTA 6 offline (Nov 19, 2026)"),
          ("https://games.gg/grand-theft-auto-vi/guides/can-you-play-grand-theft-auto-6-offline/", "games.gg: Can you play Grand Theft Auto 6 offline?"),
          ("https://gamewave.fr/gta-6/gta-6-peut-on-jouer-hors-ligne-sans-connexion-internet/", "Gamewave (French): offline test on PS5 (Nov 18, 2026)"),
          ("https://www.gtaboom.com/sony-playstation-30-day-drm-timer-explained-9a9a", "GTA Boom: Sony explains the digital license check"),
          (RS_ED, "Rockstar Support: GTA VI platforms, editions and versions"),
          (RS_INST, "Rockstar Support: GTA VI installation requirements")],
 related=["issues/physical-edition-no-disc.html", "issues/psn-down.html", "pc-online/gta-6-online.html"]),
dict(es="preguntas/notas-analisis.html", en="questions/review-scores.html",
 reviewed=("2026-12-16", "Reviewed December 16, 2026"),
 title="GTA 6 Review Scores: 99 on Metacritic, Game of the Year",
 h1="What is GTA 6's review score?",
 desc="GTA 6 holds a 99 on Metacritic and a 98 on OpenCritic, and won Game of the Year at The Game Awards 2026 with eight awards. Scores and awards, with sources.",
 chip=VAR,
 answer="A 99 on Metacritic, tied with Zelda: Ocarina of Time for the highest score ever, and a 98 on OpenCritic from 166 reviews (as of December 16, 2026). It also won Game of the Year at The Game Awards 2026.",
 body="""<h2>The averages</h2>
<table>
<thead><tr><th>Aggregator</th><th>Score</th><th>Reviews</th><th>As of</th></tr></thead>
<tbody>
<tr><td>Metacritic</td><td>99</td><td>109</td><td>Nov 18, 2026 (Dexerto)</td></tr>
<tr><td>Metacritic (PS5)</td><td>99</td><td>about 150</td><td>Nov 19, 2026 (Vandal)</td></tr>
<tr><td>OpenCritic</td><td>98</td><td>166</td><td>Dec 16, 2026 (OpenCritic)</td></tr>
</tbody>
</table>
<p>With a 99, GTA 6 ties The Legend of Zelda: Ocarina of Time as Metacritic's best-reviewed game, according to Dexerto and Vandal. The review count keeps rising, but the average has barely moved since launch.</p>
<h2>Some scores</h2>
<ul>
<li><strong>10/10:</strong> IGN, Push Square and Vandal.</li>
<li><strong>No score:</strong> Kotaku, which doesn't score games.</li>
</ul>
<h2>Awards: The Game Awards 2026</h2>
<p>GTA 6 won eight awards, including Game of the Year, according to Wccftech and The Loadout (December 11 and 14). It's Rockstar's first Game of the Year at the show.</p>
<ul>
<li>Game of the Year</li>
<li>Best Game Direction</li>
<li>Best Narrative</li>
<li>Best Score and Music</li>
<li>Best Audio Design</li>
<li>Best Performance: Manni L. Perez as Lucia (more in <a href="../leonida/voice-actors-cast.html">voice actors and cast</a>)</li>
<li>Best Action/Adventure Game</li>
<li>Players' Voice, the only fan-voted award</li>
</ul>
<p>Counting its Most Anticipated Game wins in 2024 and 2025, it's the most-awarded game in the show's history, per Wccftech. In a single year it doesn't beat Clair Obscur: Expedition 33's nine wins in 2025.</p>
<h2>Critic scores vs. player opinion</h2>
<p>Metacritic and OpenCritic averages come from critics. User scores are separate and swing more with current problems, like early bugs (see <a href="../issues/not-loading-fixes.html">loading errors</a>) or patch changes (see <a href="../pc-online/patch-notes-updates.html">patch notes</a>). To decide whether it's for you, also check <a href="how-long-to-beat.html">how long it is</a> and <a href="../issues/ps5-pro-vs-ps5-vs-xbox.html">which console runs it best</a>.</p>""",
 sources=[("https://www.dexerto.com/gta/gta-6-is-the-joint-best-reviewed-game-of-the-all-time-3429300/", "Dexerto: GTA 6 is the joint best-reviewed game of all time (Nov 18, 2026)"),
          ("https://opencritic.com/game/15398/x/reviews", "OpenCritic: Grand Theft Auto VI reviews (checked Dec 16, 2026)"),
          ("https://www.thewrap.com/industry-news/tech/gta-vi-review-roundup/", "TheWrap: GTA VI review roundup (Nov 18, 2026)"),
          ("https://vandal.elespanol.com/noticia/2026322031/gta-6-en-directo-ltimas-noticias-reacciones-y-todo-sobre-el-lanzamiento-del-juego-de-rockstar/", "Vandal (Spanish): GTA 6 launch live coverage"),
          ("https://wccftech.com/grand-theft-auto-vi-wins-goty-tga-2026-most-awarded-game/", "Wccftech: GTA VI wins GOTY at TGA 2026 (Dec 11, 2026)"),
          ("https://theloadout.com/gta-6-wins-game-of-the-year-and-8-awards-at-the-game-awards-2026", "The Loadout: GTA 6 wins eight awards (Dec 14, 2026)")],
 related=["questions/how-long-to-beat.html", "questions/endings-choices.html", "issues/ps5-pro-vs-ps5-vs-xbox.html"]),

dict(es="preguntas/perder-a-la-policia.html", en="questions/lose-wanted-level.html",
 reviewed=("2026-12-30", "Reviewed December 30, 2026"),
 title="How to Get Rid of Appearance Known in GTA 6 (and Lose Cops)",
 h1="How do you lose the cops in GTA 6?",
 desc="How to remove Appearance Known in GTA 6: change accessories, visit a barber or use a mask. Plus how to lower your criminal profile and lose the cops.",
 chip=OK,
 answer="To get rid of Appearance Known in GTA 6, change your accessories (cap, glasses, mask) or your hairstyle at a barber while out of police sight; changing clothes alone only clears Outfit Known, per allthings.how and GTABoom (not confirmed by Rockstar). To lower your criminal profile in GTA 6, play stealthily and kill as few people as possible: per GTABase, crouch, knock enemies out instead of killing them, and avoid explosives and headshots. To lose the cops, change your clothes and your getaway car.",
 body="""<h2 id="appearance-known">How to get rid of Appearance Known</h2>
<p>“Appearance known” means the police know what your character looks like. It shows on the pause map next to the area where cops are searching for you, and it is separate from “Outfit known” (your clothes) and from your vehicle. Per <a href="https://allthings.how/gta-6-heat-recognition-icons-explained/" rel="noopener" target="_blank">allthings.how</a> (updated Dec 23, 2026), you clear it by:</p>
<ol>
<li><strong>Changing accessories:</strong> use your loadout (L1 on PlayStation) to put on or take off a cap, glasses or a mask.</li>
<li><strong>Changing your hairstyle</strong> at a barber; the Crosstown Cutz menu reads “Change to remove appearance heat”.</li>
<li><strong>Wearing a mask before a crime</strong> and taking it off once you're out of sight.</li>
</ol>
<p>Note that swapping clothes only clears “Outfit known”, not appearance (<a href="https://www.gtaboom.com/how-to-lose-heat-in-gta-6-by-swapping-outfits-from-your-trunk-bfb7" rel="noopener" target="_blank">GTABoom</a>, Nov 19, 2026), and the vehicle needs a new car or a respray. Do it out of the police's line of sight. Even with the icons cleared, the search area stays: a new crime there can bring your Wanted Level back. <span class="chip warn">Unconfirmed</span> These are third-party guides, Rockstar hasn't published these details, and allthings.how notes that in one clothing store a mask didn't clear the icon, so results may vary. If your level won't drop, see <a href="#bug-wanted">the fixed bugs</a>.</p>
<h2>What's new compared with GTA V</h2>
<ul>
<li><strong>Criminal profile:</strong> the game tracks how you behave, and that changes how police and the wider world treat you (Push Square, Kotaku).</li>
<li><strong>Radio descriptions:</strong> officers share details about Jason and Lucia with each other over the radio, so your look matters (Kotaku).</li>
<li><strong>Clothes:</strong> Kotaku says you can change clothes if you have heat, and Push Square says a change of clothes and getaway car can let you slip past the police undetected.</li>
<li><strong>Non-lethal shots:</strong> you can target non-vital areas to incapacitate people without killing them (Push Square). Kotaku notes that a violent streak can get you labeled a psycho by the criminal profile system.</li>
</ul>
<h2>How to lower your criminal profile</h2>
<p>The criminal profile tracks how you play, not just how wanted you are. According to the community-written <a href="https://www.gtabase.com/gta-6/articles/how-to-lower-criminal-profile-in-gta-6" rel="noopener" target="_blank">GTABase guide</a>, these habits lower it or keep it from rising:</p>
<ul>
<li><strong>Stealth:</strong> crouch whenever you aren't in a hurry. Loud guns and explosives forfeit the stealth bonus.</li>
<li><strong>Distraction:</strong> throw bottles or cans, or use the whistle to lure an enemy away without being detected.</li>
<li><strong>Knock-outs:</strong> sneak up on an enemy who hasn't spotted you and use the grab prompt.</li>
<li><strong>Avoid kills:</strong> no headshots (they're lethal); with Focus, aim at arms or legs. Skip explosives too, including propane tanks.</li>
<li><strong>Retry from the checkpoint</strong> if you're detected, and consider a separate save slot in case you can't recover.</li>
<li><strong>Animals:</strong> killing them counts as psychotic (except bears or crocodiles in self-defense); feeding Jason's snake Dolores or petting cats and dogs helps.</li>
</ul>
<p>Jason and Lucia have separate profiles. Per GTABase you check yours with D-pad right, and the top level, “Irredeemable”, can't be lowered without glitches; we couldn't confirm that in a second source.</p>
<p><span class="chip warn">Unconfirmed</span> Level names differ between sources: GTABase lists Professional, Hardened, Violent, Psycho and Irredeemable, while <a href="https://www.pcgamer.com/games/grand-theft-auto/gta-6s-criminal-profile-system-sounds-pretty-interesting-isnt-a-direct-copy-of-red-deads-honor-system/" rel="noopener" target="_blank">PC Gamer</a>, relaying another outlet's preview, lists Professional, Aggressive, Violent, Psycho and a “shattered” state that can't change. Rockstar hasn't published the list, so treat the names as indicative (reviewed December 11, 2026).</p>
<h2>What follows from that</h2>
<p>Getting out of sight and changing your look works better than fleeing at full speed in the same car and outfit. This page summarizes what reviews describe; we'll expand it as reliable guides cover the wanted system in more detail.</p>
<h2 id="bug-wanted">If your Wanted Level won't drop</h2>
<p>That was a bug. Per Rockstar's official notes, the November 23 update fixes not being able to lose your Wanted Level, and the November 30 update fixes Wanted levels rising, falling or applying with no witnesses. Install the latest version (see <a href="../pc-online/patch-notes-updates.html">patch notes</a>).</p>""",
 sources=[("https://allthings.how/gta-6-heat-recognition-icons-explained/", "allthings.how: GTA 6 heat recognition icons (Dec 23, 2026)"),
          ("https://www.gtaboom.com/how-to-lose-heat-in-gta-6-by-swapping-outfits-from-your-trunk-bfb7", "GTABoom: lose heat by swapping outfits (Nov 19, 2026)"),
          ("https://www.gtabase.com/gta-6/articles/how-to-lower-criminal-profile-in-gta-6", "GTABase: how to lower your criminal profile"),
          ("https://www.pcgamer.com/games/grand-theft-auto/gta-6s-criminal-profile-system-sounds-pretty-interesting-isnt-a-direct-copy-of-red-deads-honor-system/", "PC Gamer: GTA 6 criminal profile system"),
          (TK, "Kotaku: Grand Theft Auto 6 review"),
          (PSQ, "Push Square: Grand Theft Auto 6 review"),
          ("https://support.rockstargames.com/articles/sN5pEdFYZdlvijKXd6xpJ/grand-theft-auto-vi-launch-updates-ps5-xbox-series-x-or-s", "Rockstar Support: November 23, 2026 update (Wanted Level)"),
          ("https://support.rockstargames.com/articles/2Xfk96a8GyQSMKFrogTzNL/gtavi-title-update-930-087-001-notes-ps5-xbox-series-x-or-s", "Rockstar Support: Title Update 930.087.001 (police and Wanted system)")],
 related=["questions/weapons.html", "money/make-money.html", "questions/cheats.html"]),

dict(es="preguntas/trofeos-logros.html", en="questions/trophies-achievements.html",
 title="GTA 6 Trophies and Achievements: How Many and the Platinum",
 h1="How many trophies and achievements does GTA 6 have?",
 desc="GTA 6 has 55 trophies and achievements, sources say: a PS5 Platinum and 1,000 Gamerscore on Xbox. Which can be missed and what's unconfirmed.",
 chip=PART,
 answer="GTA 6 has 55 trophies on PS5 and 55 achievements on Xbox, according to GGRecon and GTABase, with a Platinum called “Vice Got a Price!” Several outlets trace the count to a data leak, and we haven't found a list published by Rockstar (Dec 22, 2026).",
 body="""<h2>What the sources say</h2>
<ul>
<li><strong>PS5:</strong> 55 trophies: 1 Platinum, 2 Gold, 6 Silver and 46 Bronze.</li>
<li><strong>Xbox Series X|S:</strong> 55 achievements worth 1,000 Gamerscore. The PlayStation Platinum maps to a “Mythic” achievement that awards no points.</li>
<li><strong>Platinum:</strong> “Vice Got a Price!”, unlocked by earning everything else.</li>
</ul>
<p>These details come from GTABase's guide, last updated November 18, 2026. According to that guide, 28 of them are hidden.</p>
<h2>How to get the Platinum</h2>
<p>According to GGRecon (published Nov 19, 2026, modified Nov 30), the Gold trophy “A Long Road” asks you to reach 100% completion, and the Platinum comes from having all the others. GGRecon puts the main story alone at about 80 hours, before side content; see <a href="how-long-to-beat.html">how long GTA 6 takes</a>.</p>
<h2>Specific trophies GGRecon names</h2>
<ul>
<li><strong>Master of None:</strong> try each of the nine activity types once.</li>
<li><strong>Not Kudos:</strong> win 20 different races.</li>
<li><strong>Don't Touch My Deck:</strong> complete any three collectible card sets.</li>
<li><strong>Positive Mental Attitude:</strong> tied to a meditation session with Lucia in Chapter 1. <span class="chip warn">Unconfirmed</span> that the trophy really requires it; GGRecon suggests doing it to be safe.</li>
</ul>
<h2>Can you miss any?</h2>
<p>According to GGRecon, most can be earned after the credits, so you don't need a perfect first run. The only hinted missable is the Chapter 1 meditation, so keep a separate save before it (<a href="how-to-save.html">how to save</a>). GGRecon also says there are no online or DLC trophies. To redo challenges, see <a href="replay-missions.html">how to replay missions</a>.</p>
<h2>What isn't confirmed</h2>
<p>Notebookcheck and Insider Gaming reported the 55 figure as a data leak, and GTABase itself marks the exact steps for several achievements as unconfirmed. We haven't found an official list from Rockstar, so the total and names could change. That's why we give the figure as “according to” those sites rather than as official. GGRecon itself cites secondary sources (Push Square via Exophase, and GTABase), not Rockstar.</p>
<h2>Cheats and trophies</h2>
<p>Using cheats disables trophies and achievements. See <a href="cheats.html">how GTA 6 cheats unlock</a>.</p>""",
 sources=[("https://www.ggrecon.com/articles/gta-6-trophies-achievements-list-platinum/", "GGRecon: trophy list and Platinum (Nov 19, 2026, modified Nov 30)"),
          ("https://www.gtabase.com/articles/gta-6/gta-6-achievements-trophies-list-ps5-xbox-series", "GTABase: GTA 6 trophies and achievements guide (updated Nov 18, 2026)"),
          ("https://notebookcheck.net/GTA-6-leak-reveals-more-PS5-trophies-and-Xbox-achievements-on-release-date-than-GTA-5.1445073.0.html", "Notebookcheck: the trophy and achievement leak"),
          ("https://insider-gaming.com/app/post/gta-6-55-trophies-achievements-mythic-platinum", "Insider Gaming: 55 trophies and achievements")],
 related=["questions/cheats.html", "questions/how-long-to-beat.html", "questions/endings-choices.html"]),

dict(es="preguntas/armas.html", en="questions/weapons.html",
 title="GTA 6 Weapons List: Categories, Limits and Storage",
 h1="What weapons are in GTA 6?",
 desc="GTA 6 weapons list by category: pistols, shotguns, rifles and more. How many there are, how you get them, how many you can carry and where they're kept.",
 chip=ONE,
 answer="According to GTABase, GTA 6 has 205 confirmed weapons plus 24 equipment items and 5 ammo types, with more still to be found (as of December 23, 2026). You buy them in shops, carry two short and two long guns, and bought weapons aren't lost: they're kept in the gunsmith's Arsenal or your personal vehicle's trunk.",
 body="""<h2>Weapons list by category</h2>
<p>GTABase groups weapons into assault rifles, pistols, shotguns, SMGs, melee, sniper rifles, tactical rifles, light machine guns, launchers and throwables. Ammo types listed: heavy, shotgun, pistol, spear and rockets.</p>
<p><span class="chip warn">Unconfirmed</span> Specific names come from Beebom, in a list updated on November 16, <strong>before launch</strong>, where many details are “expected” rather than confirmed. Treat them as a guide, not a closed list:</p>
<table>
<thead><tr><th>Category</th><th>Examples (per Beebom)</th></tr></thead>
<tbody>
<tr><td>Pistols and revolvers</td><td>Girardi ES9, Klose K17, Mustang .357, Nipper .38, Hawk &amp; Little Morgan</td></tr>
<tr><td>Shotguns</td><td>Double-barreled, pump action, Moreland 850</td></tr>
<tr><td>SMGs and machine guns</td><td>Compact SMG, Micro SMG, MP5-style, Combat MG</td></tr>
<tr><td>Assault rifles</td><td>Assault Rifle (AK-47-style), Carbine Rifle, Service Carbine, Micro Draco</td></tr>
<tr><td>Sniper rifles</td><td>Bolt Action Sniper, Assault Sniper, Hunter Rifle</td></tr>
<tr><td>Launchers</td><td>Grenade launcher and RPG</td></tr>
<tr><td>Throwables</td><td>Grenade, Molotov, flashbang, smoke grenade, speargun</td></tr>
<tr><td>Melee</td><td>Brass knuckles, baseball bat, crowbar, golf club, hammer, knife, pool cue</td></tr>
</tbody>
</table>
<p>Of the pre-order extras, per Beebom, the customized Girardi ES9, Lucia's Klose K17 variant and the Hawk revolver come with the Ultimate Edition.</p>
<h2>How you get them and how many you can carry</h2>
<p>According to Vandal's guide (November 27, 2026):</p>
<ul>
<li>Weapons are bought in shops, which offer “Limited”, “Standard”, “Expanded” and “Hunting” selections. The catalog grows as you buy, and some show “Out of stock” until you progress the story.</li>
<li>Variants, with their own look and upgrades and no further modifications, are found or earned (missions, map locations), and some shops sell them.</li>
<li>Each weapon has damage, accuracy, handling (mostly recoil) and range, which change with modifications.</li>
<li>Limit: two short weapons and two long ones, with only one long gun on your back. Weapons taken from enemies or the ground can't be kept.</li>
<li>Weapons are shared between Jason and Lucia, but modifications aren't: a suppressor bought with Jason is only Jason's.</li>
</ul>
<h2>Where your guns are stored</h2>
<ul>
<li>Bought weapons aren't lost when dropped: per Vandal they stay in the gunsmith's Arsenal or your personal vehicle's trunk. GTABase adds they can also be picked up from Ammu-Nation lockers.</li>
<li>Some Ammu-Nation locations carry unique regional weapons (GTABase).</li>
</ul>
<h2>What's the best gun?</h2>
<p>We haven't found a reliable ranking made with the released game; the ones circulating predate launch. GTABase itself says its list covers weapons known “so far”, and Vandal's short- and long-weapon sections were still empty on November 27.</p>
<p>For how gunplay affects police attention, see <a href="lose-wanted-level.html">how to lose the cops</a>; to pay for guns, <a href="../money/make-money.html">how to make money early</a>.</p>
<p class="note">We'll revisit this page once a closed list exists with the game out. Last checked: December 23, 2026.</p>""",
 sources=[("https://www.gtabase.com/weapons/gta-6/", "GTABase: GTA 6 weapons database (November 2026)"),
          ("https://vandal.elespanol.com/guias/guia-grand-theft-auto-vi-trucos-consejos-y-secretos/armas", "Vandal (Spanish): GTA 6 weapons (Nov 27, 2026)"),
          ("https://beebom.com/gta-6-weapons/amp/", "Beebom: GTA 6 weapons list (updated Nov 16, 2026, pre-launch)")],
 reviewed=("2026-12-23", "Reviewed December 23, 2026"),
 related=["questions/lose-wanted-level.html", "questions/cheats.html", "money/make-money.html"]),

dict(es="preguntas/cooperativo.html", en="questions/co-op.html",
 title="GTA 6 Co-op for 2 Players: What Is Confirmed",
 h1="Does GTA 6 have co-op?",
 desc="Can you play GTA 6 co-op with 2 players? Rockstar hasn't confirmed co-op or split screen. What's rumor and where online stands.",
 chip=PART,
 answer="GTA 6 co-op for 2 players: nothing is confirmed. Rockstar hasn't announced co-op for the story or split screen, and the game launched as a single-player experience with no online mode.",
 body="""<h2>Co-op, split screen and online: three different things</h2>
<ul><li><strong>Story co-op (2 players):</strong> not confirmed.</li><li><strong>Split screen on the same couch:</strong> we haven't found confirmation from Rockstar.</li><li><strong>Online with other players:</strong> no online mode announced; without it there are no networked sessions.</li></ul>
<h2>The closest thing to co-op</h2>
<p>The closest thing shown officially is switching between the two protagonists, Jason and Lucia, as the story progresses. Details in <a href="switch-characters.html">how to switch characters</a>.</p>
<h2>Rumors</h2>
<p>Some leakers have talked about a two-player campaign, but Rockstar hasn't confirmed it. In October, <a href="https://www.que.es/2026/10/18/gta-6-cooperativo-campana/" rel="noopener" target="_blank">que.es</a> (Spanish) headlined that the campaign 'will be for two'; we couldn't check it against a Rockstar announcement, so <span class="chip warn">Unconfirmed</span>. GTABase also has an article on <a href="https://www.gtabase.com/gta-6/articles/can-you-play-gta-6-in-co-op-or-split-screen" rel="noopener" target="_blank">co-op and split screen</a>, which reaches the same conclusion: GTA 6 is single-player and the PlayStation and Xbox stores list it that way.</p>
<h2>And online?</h2>
<p>GTA 6 launched as a single-player experience and Rockstar hasn't announced an online mode or a date. See the <a href="../pc-online/gta-6-online.html">current status of GTA 6 Online</a>.</p>""",
 sources=[("https://www.que.es/2026/10/18/gta-6-cooperativo-campana/", "que.es: headline about a two-player campaign (Oct 18, 2026; unconfirmed)"),
          ("https://www.svg.com/2245882/gta-6-online-multiplayer-rockstar-updates/", "SVG: What Rockstar has (and hasn't) said about GTA 6 multiplayer"),
          ("https://beebom.com/gta-6-single-player-game/", "Beebom: Is GTA 6 single-player only at launch?")],
 related=["pc-online/gta-6-online.html", "questions/switch-characters.html", "questions/play-offline.html", "pc-online/gta-plus.html"]),

dict(es="preguntas/misiones-capitulo-1.html", en="questions/chapter-1-missions.html",
 title="How Many Chapters Does GTA 6 Have? Missions Per Chapter",
 h1="How many chapters does GTA 6 have?",
 desc="GTA 6 has a Prologue and five chapters. Chapter names, missions per chapter per GTABase, the full Chapter 1 list and the missions you can miss.",
 reviewed=("2026-12-28", "Reviewed December 28, 2026"),
 chip=PART,
 answer="How many chapters does GTA 6 have? Five, plus a Prologue. GTABase's launch-week list puts 27 missions in Chapter 1, from “Gone Fishing” to “Discharge Time.” Two optional missions can be missed for good.",
 body="""<h2>How many chapters are there, and what are they called?</h2>
<p>Five chapters after the Prologue. Per GTABase, the last four are “Paradise Lost” (18 missions), “Tits Ass Drug Money” (31), “Vice City, Baby” (35) and “Top of the World, Ma” (10). Chapter 1 has 27, and GamerBlurb titles it “Just Like Paradise” (one source, unconfirmed).</p>
<p><span class="chip warn">Unconfirmed</span> Totals depend on who counts: GamerBlurb (Nov 20, 2026) adds up to 91 main missions (22, 11, 26, 25 and 7 per chapter), probably leaving out the optional tasks GTABase numbers. Rockstar has not published an official figure. Chapter 3 is the longest by mission count in both lists. For playtime, see <a href="how-long-to-beat.html">how long GTA 6 takes to beat</a>.</p>
<h2>Prologue</h2>
<p>A single mission, also called “Prologue.”</p>
<h2>Chapter 1 story missions</h2>
<p>Titles only, in GTABase's order (it skips number 24):</p>
<ol start="2">
<li>Gone Fishing</li><li>Gear Up</li><li>Unwanted Attention</li><li>Pipework</li><li>Lab Fees</li><li>Just a Scratch</li>
<li>Get Shirley's Rum <em>(optional, missable)</em></li><li>Steal the Scooter <em>(optional, missable)</em></li>
<li>Hey Arnold!</li><li>Island Dreams</li><li>Feng Shui</li><li>Coming Home</li><li>Clean Up After Donnie</li><li>Buck Me</li>
<li>Down to Earth</li><li>Deposit Cash Into BuckMe</li><li>Save for the Future</li><li>Day Release</li><li>Clear Skies</li>
<li>Building a Life</li><li>Swamped</li><li>Don Gone</li>
</ol>
<ol start="25"><li>Recalibration</li><li>Tourist Trap</li><li>Home Sweet Home</li><li>Discharge Time</li></ol>
<h2>Optional activities</h2>
<p>GTABase also lists optional tasks in Chapter 1, not marked as missable: Pick Up Groceries, Buy Flowers, Buy Lucia a Necklace, Get The Chop, Get Lucia's Clothes, Find the Lost Drugs, Clock Out and Donnie's Lost Drugs.</p>
<h2>Which ones can you miss?</h2>
<p>GTABase flags “Get Shirley's Rum” and “Steal the Scooter” as optional and missable. Spanish outlet Vandal's guide, which also lists them, orders the chapter slightly differently, so treat the exact order as provisional. Since <a href="replay-missions.html">missions can't be replayed</a>, save first: see <a href="how-to-save.html">how to save</a>.</p>""",
 sources=[("https://www.gtabase.com/gta-6/missions/", "GTABase: GTA 6 story missions list"),
          ("https://vandal.elespanol.com/guias/guia-grand-theft-auto-vi-trucos-consejos-y-secretos/historia-y-misiones", "Vandal (Spanish): GTA 6 story and missions guide (Nov 19, 2026)"),
          ("https://gamerblurb.com/articles/how-many-chapters-are-in-gta-6-all-5-explained", "GamerBlurb: How many chapters are in GTA 6 (Nov 20, 2026)")],
 related=["questions/replay-missions.html", "questions/how-to-save.html", "questions/how-long-to-beat.html"]),

# ---------------------------------------------------------------- MONEY
dict(es="dinero/ganar-dinero.html", en="money/make-money.html",
 title="How to Make Money Fast in GTA 6: Best Early-Game Methods",
 h1="How do you make money fast in GTA 6?",
 desc="The best ways to make money early in GTA 6: robbing other criminals, stealing cars for fences, Bret's hunts and the Ambrosia demolition derby.",
 chip=OK,
 answer="Early on, the best earners are robbing other criminals mid-crime, stealing cars for fences like Moses, hunting for Bret and the demolition derby at Ambrosia Raceway.",
 body="""<h2>Early-game methods</h2>
<p>Summarized from PC Gamer and GamesRadar (in-game dollars):</p>
<ul>
<li><strong>Rob other criminals mid-crime:</strong> $1,000 to $15,000. PC Gamer calls it the best advice for making money.</li>
<li><strong>Steal cars for fences</strong> (from Chapter 2): $1,000 to $20,000 depending on the model and fence. Moses usually pays one to a few thousand per car; Randy, from Chapter 3, pays more for high-end cars.</li>
<li><strong>Hunting for Bret</strong> (Chapter 2, Jason only): from hundreds to thousands per kill; PC Gamer got $2,500 for a large boar.</li>
<li><strong>Demolition derby at Ambrosia Raceway:</strong> $3,800 to $6,300 per win, and you can repeat it.</li>
<li><strong>Store robberies through the back door</strong> (from Chapter 3): the snap gun lets you pick locks and skip alarms; PC Gamer puts the take at $6,000 to $15,000.</li>
<li><strong>Pilot Pete's drops</strong> (Chapter 4): timed package drops from his plane for $10,000 to $20,000, per PC Gamer.</li>
</ul>
<h2>Other options</h2>
<ul>
<li>Mug people or hold up cashiers, and once you can afford a winch from a Mod Shop, rip out ATMs (GamesRadar).</li>
<li>Sell cars at Pay 'n' Spray (more in <a href="keep-cars-garages.html">how to keep or sell a car</a>).</li>
<li>Check the Robberies section of the map index, which shows the potential score of each target (GamesRadar).</li>
</ul>
<p>Cash in your pocket isn't safe: see <a href="buckme-bank.html">how the BuckMe bank works</a>.</p>""",
 sources=[("https://www.pcgamer.com/games/grand-theft-auto/gta-6-how-to-make-money/", "PC Gamer: GTA 6, the fastest ways to make money"),
          ("https://www.gamesradar.com/games/grand-theft-auto/gta-6-make-money-fast/", "GamesRadar: How to farm money in GTA 6 and make cash fast")],
 related=["money/buckme-bank.html", "money/keep-cars-garages.html", "questions/lose-wanted-level.html"]),

dict(es="dinero/banco-y-ahorros.html", en="money/buckme-bank.html",
 reviewed=("2026-12-26", "Reviewed December 26, 2026"),
 title="Do You Lose Money When You Die in GTA 6? BuckMe Explained",
 h1="Do you lose money when you die in GTA 6?",
 desc="Do you lose money when you die in GTA 6? Pocket cash, yes; BuckMe checking and Family Savings, no. What else you lose and how to protect your money.",
 chip=ONE,
 answer="Do you lose money when you die in GTA 6? Only what you're carrying: you lose the cash in your pockets if you're Wasted or Busted, but not what's in BuckMe checking or Family Savings. Be careful: money put into Family Savings can never come back out.",
 body="""<h2>Pocket cash</h2>
<p>Jason and Lucia can each carry up to $20,000 in cash. Most businesses take it for purchases up to $1,000. If you're Wasted or Busted, you lose all of it.</p>
<h2>BuckMe checking account</h2>
<p>It unlocks during Chapter 1 and handles every purchase over $1,000. Open the BuckMe app from your phone (d-pad up). Each character has their own account, and balance limits rise as the story goes on, with upgrades flagged in Chapters 2, 3 and 4. If you hit the limit, incoming payments sit as pending until there's room.</p>
<h2>Family Savings: one-way only</h2>
<p>Family Savings is shared between Jason and Lucia and has five savings goals. Once money goes in, it can never be transferred out, though bigger balances earn more interest when the limit rises. Think before you transfer.</p>
<h2>What you lose and what you keep</h2>
<ul>
<li><strong>Pocket cash:</strong> all lost when Wasted or Busted.</li>
<li><strong>BuckMe checking:</strong> safe.</li>
<li><strong>Family Savings:</strong> safe, but it can't be withdrawn.</li>
</ul>
<h2>What else you lose when you die</h2>
<p>According to Dot Esports (checked December 26, 2026), you also lose weapons and vehicles you don't own (ones picked up from enemies or stolen) and stash bags if you die carrying them in a vehicle. You keep owned weapons and vehicles (re-equip from your trunk or an Ammu-Nation locker), money in the bank or a safehouse, your Criminal Profile and your relationship with Lucia. The same guide mentions a possible small BuckMe fee on respawn but gives no amount: <span class="chip warn">Unconfirmed</span>.</p>
<p>A pre-launch report (Vandal, September 27, 2026, based on a content creator who watched a studio demo) said that getting busted costs only "part" of your money, with no percentage. We keep to GamesRadar and GTABase: all pocket cash is lost. If you've seen different, tell us.</p>
<h2>How to keep your money safe</h2>
<ul>
<li>Deposit cash at an ATM after every job, before you drive off; your phone's ATM Finder shows the nearest one.</li>
<li>Keep your pockets light before robberies, raids or long getaways.</li>
<li>Stash bags in your trunk can still be lost if you don't shake the cops, so get them to a fence quickly.</li>
<li>Move money into Family Savings before your checking balance nears its limit, so payments keep arriving.</li>
</ul>
<p>According to GTABase (a single source, <span class="chip warn">Unconfirmed</span>), savings goals raise your checking limit: $5,000 saved gives $15,000, $10,000 gives $100,000 and $100,000 gives $500,000. It also advises having $5,000 in Family Savings before Chapter 1 ends, because pocket cash and checking are lost when Tourist Trap begins. Checked December 9, 2026.</p>
<p>Related: <a href="make-money.html">how to make money early on</a> and <a href="../questions/lose-wanted-level.html">how to lose a wanted level</a>.</p>
<h2>BuckMe interest: fixed on November 30</h2>
<p>Rockstar's official notes for the November 30 update fix an issue that blocked interest payments on BuckMe balances. If you weren't getting interest, install the update. More in <a href="../pc-online/patch-notes-updates.html">GTA 6 patch notes</a>.</p>
<p>The account basics come from GamesRadar's guide; the safety tips and limits come from GTABase.</p>""",
 sources=[("https://dotesports.com/gta/guides/what-happens-when-you-die-in-gta-6", "Dot Esports: What happens when you die in GTA 6"),
          ("https://vandal.elespanol.com/noticia/2026270007/asi-te-penalizara-gta-6-si-te-arrestan-o-mueres-en-combate-adios-a-tus-armas-y-a-una-buena-suma-de-dinero/", "Vandal: death and arrest penalties (Sept. 27, 2026, in Spanish)"),
          ("https://www.gamesradar.com/games/grand-theft-auto/gta-6-money-buckme-bank-account-manage/", "GamesRadar: How to manage money in GTA 6 and use BuckMe bank"),
          ("https://www.gtabase.com/gta-6/articles/how-to-keep-your-money-safe-in-gta-6", "GTABase: How to keep your money safe in GTA 6"),
          ("https://support.rockstargames.com/articles/2Xfk96a8GyQSMKFrogTzNL/gtavi-title-update-930-087-001-notes-ps5-xbox-series-x-or-s", "Rockstar Support: Title Update 930.087.001 notes (BuckMe interest)")],
 related=["money/make-money.html", "money/keep-cars-garages.html", "questions/how-to-save.html"]),

dict(es="dinero/coches-garajes.html", en="money/keep-cars-garages.html",
 reviewed=("2026-12-16", "Reviewed December 16, 2026"),
 title="How to Keep Stolen Cars in GTA 6: Pay 'n' Spray and Garages",
 h1="How do you keep a car in GTA 6?",
 desc="How to keep a stolen car in GTA 6: register it at a Pay 'n' Spray. Every garage, free and for sale, with prices and spaces.",
 chip=OK,
 answer="Register it at a Pay 'n' Spray and store it in a garage. Four free garages unlock through the story (8 spaces in total) and eight are for sale, one space each, from $5,000 ($4,000 with BuckMe Gold).",
 body="""<h2>Registering stolen cars</h2>
<p>According to German site PC Games, stolen cars have to be registered at a Pay 'n' Spray so you can keep them. Unregistered cars show up gray on the radar and disappear after a restart.</p>
<h2>Free story garages</h2>
<p>They unlock as you progress through the story, according to KeenGamer (Dec 2, 2026). We leave out mission names to avoid spoilers.</p>
<table>
<thead><tr><th>Garage</th><th>Area</th><th>Spaces</th><th>When</th></tr></thead>
<tbody>
<tr><td>Port Gellhorn Station</td><td>Port Gellhorn</td><td>1</td><td>Chapter 2 (the first)</td></tr>
<tr><td>Thompson Court</td><td>Ocean Beach</td><td>2</td><td>Chapter 4</td></tr>
<tr><td>NE 15th Street</td><td>Stockyard</td><td>2</td><td>Chapter 5</td></tr>
<tr><td>Pegassi Residences</td><td>Tequesta Retreat</td><td>3</td><td>Chapter 5</td></tr>
</tbody>
</table>
<p>Special editions add one more each: the Ultimate Edition includes Paradise, and the pre-order Vintage Vice City Pack includes Shore Court (Beebom).</p>
<h2>Garages for sale</h2>
<p>You buy them in the Vice City Real Estate phone app. Each has one space. Prices per KeenGamer; Beebom lists the same amounts with the discount already applied.</p>
<table>
<thead><tr><th>Garage</th><th>Area</th><th>Price</th><th>With BuckMe Gold</th></tr></thead>
<tbody>
<tr><td>Mitchell Auto Center</td><td>Port Gellhorn</td><td>$5,000</td><td>$4,000</td></tr>
<tr><td>Persistence Road</td><td>Western Belville</td><td>$9,500</td><td>$7,600</td></tr>
<tr><td>7th Avenue</td><td>Salton, by the airport</td><td>$15,000</td><td>$12,000</td></tr>
<tr><td>Store n' Bolt</td><td>Northern Ambrosia</td><td>$21,000</td><td>$16,800</td></tr>
<tr><td>Wyatt Motors</td><td>Ambrosia</td><td>$27,000</td><td>$21,600</td></tr>
<tr><td>Vela Rota Drive</td><td>Capri</td><td>$30,000</td><td>$24,000</td></tr>
<tr><td>Bonita Court</td><td>Washington Island</td><td>$42,500</td><td>$34,000</td></tr>
<tr><td>Atlantic Court</td><td>Ocean Beach</td><td>$50,000</td><td>$40,000</td></tr>
</tbody>
</table>
<p>Buying them all costs $200,000 ($160,000 discounted) for 8 more spaces. Short on cash? Start with the cheap ones: they all hold one car. Ideas in <a href="make-money.html">how to make money</a>, and what BuckMe Gold is in <a href="buckme-bank.html">BuckMe bank</a>.</p>
<p>Before launch, PC Games (Sep 8, 2026, citing a Famitsu interview with Rockstar) reported that you start with room for only three personal vehicles.</p>
<h2>Getting a car delivered</h2>
<p>The Scooter Bros service brings you a car you request, according to Push Square.</p>
<h2>Selling instead of keeping</h2>
<p>If you don't want the car, Pay 'n' Spray buys it too. It's an easy way to <a href="make-money.html">make money early</a>. Looking for the fastest one to keep? See <a href="fastest-car.html">the fastest car</a>.</p>""",
 sources=[("https://www.keengamer.com/articles/guides/gta-6-all-garage-locations-and-prices/", "KeenGamer: all GTA 6 garage locations and prices (Dec 2, 2026)"),
          ("https://beebom.com/gta-6-garage-locations/", "Beebom: GTA 6 garage locations and prices (updated Nov 25, 2026)"),
          ("https://www.pushsquare.com/reviews/ps5/grand-theft-auto-6", "Push Square: GTA 6 review"),
          ("https://www.pcgames.de/GTA-6-Spiel-55239/News/Garage-Diebstahl-Autos-Fahrzeuge-1553128/", "PC Games (German): garages and vehicles in GTA 6 (Sep 8, 2026)"),
          ("https://www.gamesradar.com/games/grand-theft-auto/gta-6-make-money-fast/", "GamesRadar: how to make money fast in GTA 6")],
 related=["money/make-money.html", "money/fastest-car.html", "questions/buy-houses.html"]),

dict(es="dinero/coche-mas-rapido.html", en="money/fastest-car.html",
 title="Fastest Car in GTA 6: Ranking and Where to Find Them",
 h1="What's the fastest car in GTA 6?",
 desc="The fastest cars in GTA 6 by the game's Speed rating (Thrax 8.7, Emerus 8.3, Vitello 8.2) and how to get them, plus unconfirmed mph estimates.",
 chip=PART,
 reviewed=("2026-12-29", "Reviewed December 29, 2026"),
 answer="The fastest car in GTA 6, going by the game's Speed rating as guides report it (checked December 29, 2026), is the Truffade Thrax at 8.7 out of 10, followed by the Progen Emerus (8.3) and the Pegassi Vitello (8.2). The game shows no mph or km/h, so any speed in mph is an estimate, and guides don't all agree.",
 body="""<h2>First: the game doesn't show top speed</h2>
<p>GTA 6 gives each car a Speed rating from 0 to 10, and guides use it to rank cars. Rockstar hasn't published official top speeds. Figures in mph usually come from estimates or from GTA Online.</p>
<h2>The podium, according to guides</h2>
<ol>
<li><strong>Truffade Thrax: 8.7.</strong> No fixed parking spot published. Beebom and Tech Nerdiness tie it to Randy's stolen-car requests, and there's a spawn cheat whose code isn't known yet.</li>
<li><strong>Progen Emerus: 8.3.</strong> The easiest of the three: one sits in a container in the Waxman Island heist, no key or tracker needed (Game Rant).</li>
<li><strong>Pegassi Vitello: 8.2.</strong> Parked outside a pale-green mansion in Capri, but you need a cloned key to take it.</li>
</ol>
<h2>Estimated mph (unconfirmed)</h2>
<p>As of December 29, ProGameGuides publishes estimated top speeds taken from GTA 6 Bible, not official and not measured by us: Grotti Itali RSX 135 mph, Pegassi Tempesta 128, Pegassi Toros 127, Progen Emerus 126, Pegassi Zorrusso 125, Truffade Thrax 124 and Grotti Furia 122. <span class="chip warn">Unconfirmed</span> The order doesn't match the Speed rating (the Thrax is sixth), and the guide says it will replace estimates with in-game tests. To pick a car, trust the game's rating over these estimates.</p>
<h2>Why guides disagree</h2>
<ul>
<li>Timesaver (Nov 21) and MeowDB (Nov 22) leave out the Thrax. Timesaver puts the Emerus first; MeowDB puts the Infernus '96 with parts first (8.6).</li>
<li>GTABase's ranking is still a placeholder: on December 29 its page listed no speeds and said none were verified in-game.</li>
<li>Ratings are for stock cars; garage upgrades can change them.</li>
</ul>
<h2>Next best, and where to find them</h2>
<ul>
<li>Piccia Furia (7.8): garage of a yellow house on Palladia Lane, Peacock Estates, and outside a Capri mansion (Beebom, GamingBolt).</li>
<li>Bravado Gauntlet Hellfire (7.8): All Grade Scrapyard, southeast edge of Hamlet (Beebom).</li>
<li>Pfister Comet S2 (7.7): given to you in a story mission (Beebom).</li>
<li>Pegassi Tempesta (7.6): often parked outside the Eden Grove Mariana hotels in Vice Beach (GamingBolt, Beebom).</li>
</ul>
<h2>How to take them home</h2>
<p>Most are locked: you need the key cloner, unlocked as you progress in the story (Beebom, Detonated). Some pricey cars carry an advanced tracker. To keep one, register it at Pay 'n' Spray; Game Rant puts the Emerus at $29,000. More in <a href="keep-cars-garages.html">garages and Pay 'n' Spray</a>. The Grotti Cheetah '95 is only in the Ultimate Edition (see <a href="../pc-online/price-editions.html">editions</a>). Also: <a href="../questions/how-long-to-beat.html">how long GTA 6 is</a> and <a href="../questions/switch-characters.html">switching between Jason and Lucia</a>.</p>""",
 sources=[("https://progameguides.com/gta/fastest-cars-in-gta-6-vehicle-top-speed/", "ProGameGuides: fastest cars in GTA 6, estimated top speeds (Nov 18, 2026, updated Dec 3)"),
          ("https://www.gtabase.com/vehicles/gta-6/thrax", "GTABase: Truffade Thrax in GTA 6"),
          ("https://beebom.com/gta-6-fastest-cars/", "Beebom: the 7 fastest cars in GTA 6 (Nov 21, 2026)"),
          ("https://www.technerdiness.com/gta/fastest-cars-gta-6/", "Tech Nerdiness: 10 fastest cars by Speed rating (Nov 22, 2026)"),
          ("https://timesaver.gg/tools/gta-6/cars/fastest", "Timesaver: fastest GTA 6 cars by Speed rating (Nov 21, 2026)"),
          ("https://meowdb.com/gta6/best-cars", "MeowDB: GTA 6 cars by stats (Nov 22, 2026)"),
          ("https://gamingbolt.com/gta-6-guide-the-10-fastest-cars-and-where-to-find-them", "GamingBolt: the 10 fastest cars and where to find them (Nov 21, 2026)"),
          ("https://gamerant.com/gta-6-nitrous-emerus-supercar-location-waxman-island-robbery/", "Game Rant: the Waxman Island heist and its Emerus (Nov 21, 2026)"),
          ("https://detonated.com/gta-6-best-car-locations/", "Detonated: rare car locations in GTA 6 (Nov 22, 2026)"),
          (RS_ED, "Rockstar Support: GTA VI editions (Ultimate Edition contents)")],
 related=["money/keep-cars-garages.html", "money/make-money.html", "pc-online/price-editions.html"]),

# ---------------------------------------------------------------- ISSUES
dict(es="problemas/no-carga-errores.html", en="issues/not-loading-fixes.html",
 title="GTA 6 Not Loading or Won't Start on PS5 or Xbox? What to Try",
 h1="GTA 6 won't load or start: what to try on PS5 and Xbox",
 desc="What to do if GTA 6 won't start: check PSN and Xbox status, update your console, free up space, and what error WS-116449-5 means.",
 chip=PART,
 answer="First check PlayStation Network or Xbox status: PSN had sign-in trouble the day before launch. Then update your console software and make sure you have enough space and the license downloaded.",
 body="""<h2>1. Check whether the service is down</h2>
<p>On November 18, roughly 1 to 3:15 p.m. ET, PlayStation Network had sign-in problems, according to Newsweek and XDA, and its status page warned of trouble launching games. Before changing anything, check:</p>
<ul>
<li><a href="https://status.playstation.com/" rel="noopener" target="_blank">PlayStation Network status</a></li>
<li><a href="https://support.xbox.com/en-US/xbox-live-status" rel="noopener" target="_blank">Xbox status</a></li>
</ul>
<p>Launch-day PSN problems have their own page: <a href="psn-down.html">PSN down at GTA 6 launch</a>.</p>
<h2>2. Update your console</h2>
<p>Make sure you're on the latest system software. On Xbox, check for console updates too.</p>
<h2>3. Check space and the download</h2>
<p>Rockstar says you need up to 212 GB free depending on your console. The physical edition has no disc: you redeem the code and download the full game. PlayStation codes are region-locked; Xbox codes aren't.</p>
<h2>4. Error WS-116449-5 on PS5</h2>
<p>PlayStation's error code list says it means the service is currently under maintenance. Wait a while, check your connection and restart your router.</p>
<h2>5. If nothing works</h2>
<p>Rockstar's <a href="https://support.rockstargames.com/VI" rel="noopener" target="_blank">GTA VI help center</a> lets you submit a request. For store or console problems, use PlayStation or Xbox support. Forbes reported updates on November 13 and 16, and no day-one patch had been announced as of November 16. See <a href="../pc-online/patch-notes-updates.html">GTA 6 patches</a>.</p>""",
 sources=[("https://www.newsweek.com/playstation-users-report-access-issues-hours-before-gta-vi-launch-12736310", "Newsweek: PlayStation users report access issues hours before GTA VI launch"),
          ("https://www.xda-developers.com/playstation-network-is-down-right-now-as-gta-6s-worldwide-launch-is-underway/", "XDA: PlayStation Network is down as GTA 6 launches"),
          ("https://www.playstation.com/en-us/support/error-codes/ps5/", "PlayStation: PS5 error codes"),
          (FORBES, "Forbes: GTA 6 release time, download size and updates (Nov 16, 2026)"),
          (RS_INST, "Rockstar Support: GTA VI installation requirements"),
          (RS_ED, "Rockstar Support: GTA VI platforms, editions and versions"),
          ("https://support.rockstargames.com/VI", "Rockstar Support: GTA VI help center")],
 related=["issues/psn-down.html", "issues/download-size.html", "pc-online/patch-notes-updates.html"]),

dict(es="problemas/tamano-descarga.html", en="issues/download-size.html",
 reviewed=("2026-12-16", "Reviewed December 16, 2026"),
 title="GTA 6 Download Size: Up to 212 GB on PS5 and Xbox",
 h1="How big is the GTA 6 download?",
 desc="GTA 6 needs up to 212 GB of free space, plus patches. Size of each update and what to do if it doesn't fit on PS5 or Xbox Series.",
 chip=VAR,
 answer="Up to 212 GB of free space depending on your console, per Rockstar, plus patches (0.6 to 2.3 GB each through December 8). On PS5 and Xbox Series the game must be on internal storage or a compatible expansion to play.",
 body="""<h2>Space</h2>
<p>Rockstar says GTA 6 requires up to 212 GB of available space depending on your device. The boxed edition doesn't help: it has no disc, just a download code (see <a href="physical-edition-no-disc.html">physical edition, no disc</a>).</p>
<h2>Patch sizes</h2>
<p>Rockstar doesn't publish sizes. These are the figures reported by outlets; details for each version in <a href="../pc-online/patch-notes-updates.html">patch notes and updates</a>.</p>
<table>
<thead><tr><th>Update</th><th>PS5</th><th>Xbox Series</th><th>Per</th></tr></thead>
<tbody>
<tr><td>Nov 13 (pre-launch)</td><td>~1 GB</td><td>~2.2 GB</td><td>Forbes</td></tr>
<tr><td>Nov 16 (pre-launch)</td><td>~600 MB</td><td>~1.6 GB</td><td>Forbes</td></tr>
<tr><td>Nov 30 (01.003.000)</td><td>~1.18 GB</td><td>~2.34 GB</td><td>Vice and Rockstar Intel</td></tr>
<tr><td>Dec 8 (01.003.001)</td><td>~612 MB</td><td>~1.77 GB</td><td>Insider Gaming</td></tr>
</tbody>
</table>
<p>Leave a few gigabytes free on top of the 212 GB: each patch needs room to download before it installs.</p>
<h2>If it doesn't fit</h2>
<ul>
<li><strong>PS5:</strong> per Sony, it supports a compatible M.2 SSD up to 8 TB, and you can play directly from it. A USB drive can store PS5 games, but you have to move them back to internal storage or the M.2 to play.</li>
<li><strong>Xbox Series X|S:</strong> per Xbox, games optimized for Series consoles play from the internal SSD or the Storage Expansion Card. A USB drive can store and move them, not run them.</li>
<li><strong>Delete what you don't use:</strong> both consoles show how much each game takes in storage settings, and uninstalling keeps your cloud saves.</li>
</ul>
<h2>Preload and unlock time (launch)</h2>
<p>Preloading started November 10: on PS5 at midnight local time; on Xbox at 00:00 GMT worldwide (7 p.m. ET on November 9). The game unlocked at midnight local time on November 19. If a store showed November 18, that was the time-zone conversion.</p>
<p>Trouble downloading or starting the game? See <a href="not-loading-fixes.html">GTA 6 won't load: errors and fixes</a>.</p>""",
 sources=[("https://support.rockstargames.com/articles/M6h7B5fJZMwG1dnzQkt4Z/grand-theft-auto-vi-installation-requirements", "Rockstar Support: GTA VI installation requirements"),
          ("https://support.rockstargames.com/articles/29jV3Cv2cCgvwM1XgtMO5o/grand-theft-auto-vi-regional-pre-load-and-release-times-on-playstation-5-and-xbox-series-x-or-s", "Rockstar Support: regional preload and release times"),
          ("https://www.forbes.com/sites/erikkain/2026/11/16/gta-6-release-date-time-ps5-xbox-series-x-download-size-day-one-update/", "Forbes: GTA 6 release time, download size and updates (Nov 16, 2026)"),
          ("https://insider-gaming.com/gta-6-december-8-update-full-patch-notes-download-size/", "Insider Gaming: December 8 update size"),
          ("https://www.playstation.com/en-us/accessories/storage-solutions/", "PlayStation: PS5 storage solutions"),
          ("https://news.xbox.com/en-us/2020/09/24/xbox-series-x-and-xbox-series-s-custom-storage-solution-primer/", "Xbox Wire: storage on Xbox Series X|S")],
 related=["issues/physical-edition-no-disc.html", "issues/not-loading-fixes.html", "pc-online/patch-notes-updates.html"]),

dict(es="problemas/edicion-fisica-sin-disco.html", en="issues/physical-edition-no-disc.html",
 title="Does GTA 6 Physical Edition Have a Disc? No, Just a Code",
 h1="Does the GTA 6 physical edition come with a disc?",
 desc="The GTA 6 physical edition has no disc, only a download code. What's in the box, PS5 region locks, Japan code expiry and what to do if it's missing.",
 chip=OK,
 answer="No: the GTA 6 physical edition comes without a disc. It's a box with a download code, and you still have to download the whole game (up to 212 GB). Checked December 16, 2026.",
 body="""<p>Rockstar's support site says the physical version contains a download code and that no disc is included. It was expected in stores for shipping and pickup from November 12, and codes could be redeemed right away to preload.</p>
<h2>What that means</h2>
<ul>
<li>You need internet and up to 212 GB free: see <a href="../issues/download-size.html">how big GTA 6 is with patches</a>.</li>
<li>Only the Standard Edition is sold physically; the Ultimate Edition is digital only, though Standard owners can buy the Ultimate upgrade.</li>
<li>Physical pre-orders included the Vintage Vice City Pack.</li>
<li>PlayStation codes are region-locked to your account's region; Xbox codes aren't.</li>
<li>With no disc to insert, you can't lend or resell it like a disc game: the code is redeemed once, on one account.</li>
</ul>
<h2>What's actually in the box</h2>
<p>The code is printed on the back of the cover, according to unboxings reported by LevelUp (Nov 14, 2026). There's nothing to insert in the console.</p>
<h2>Code expiry in Japan</h2>
<p>On copies sold in Japan, the PS5 code expires 170 days after launch, so it must be redeemed before roughly May 8, 2027, according to Digital Trends (Jul 28, 2026), which cites Rockstar's support page and says Rockstar blames "regional regulations". It doesn't apply to Xbox codes. <span class="chip warn">Unconfirmed</span> elsewhere: we haven't seen an expiry date for other markets.</p>
<h2>If your box has no code</h2>
<p>Some PS5 and Xbox Series X|S buyers reported copies with a white-and-grey strip where the code should be, according to LevelUp (Nov 14, 2026). Per that report, stores refused replacements and Rockstar hadn't commented. There's no official fix published, so the sensible steps are:</p>
<ol>
<li>Don't buy a code from a third party.</li>
<li>Keep the receipt and photograph the back of the box.</li>
<li>Go back to the store and contact Rockstar Support.</li>
</ol>
<h2>Buying it as a gift?</h2>
<p>If it's for someone whose PlayStation account is registered in another country, check the code's region first. Xbox doesn't have that problem. More checks and ideas in our <a href="../questions/gta-6-gift-guide.html">GTA 6 gift guide</a>. Still deciding? See <a href="../pc-online/price-editions.html">each edition's price</a> and whether <a href="../questions/play-offline.html">you can play offline</a> once it's downloaded.</p>""",
 sources=[(RS_ED, "Rockstar Support: GTA VI platforms, editions and versions (updated Nov 18, 2026)"),
          (RS_INST, "Rockstar Support: GTA VI installation requirements"),
          ("https://es.digitaltrends.com/videojuego/tu-copia-fisica-de-gta-6-podria-caducar-antes-incluso-de-que-lo-juegues/", "Digital Trends: Japan code expiry (Jul 28, 2026)"),
          ("https://www.levelup.com/noticias/copias-de-gta-6-sin-codigo-de-descarga-jugadores-reportan-un-preocupante-defecto-en-su-edicion-fisica-del-titulo/", "LevelUp: copies without a download code (Nov 14, 2026)")],
 related=["issues/download-size.html", "pc-online/price-editions.html", "questions/play-offline.html"]),

dict(es="problemas/ps5-pro-ps5-xbox.html", en="issues/ps5-pro-vs-ps5-vs-xbox.html",
 title="GTA 6 PS5 Pro vs PS5 vs Xbox Series X|S: Which Runs It Best?",
 h1="GTA 6 on PS5 Pro vs PS5 vs Xbox: where does it look best?",
 desc="GTA 6 runs at 30fps on every console. Resolution and stability differences between PS5 Pro, PS5, Series X and Series S.",
 chip=OK,
 answer="It targets 30fps on every console, with no performance mode. Digital Foundry rates PS5 Pro as the best option and Series S as the hardest to recommend.",
 body="""<h2>What's confirmed</h2>
<ul>
<li>Rockstar says the game targets 30 frames per second (Kotaku).</li>
<li>There's no 40fps mode on any console, PS5 Pro included (Vandal).</li>
<li>On PS5 Pro, the game uses PSSR upscaling and ray tracing (Kotaku).</li>
</ul>
<h2>What Digital Foundry measured</h2>
<p>As summarized by AltChar and Pure Xbox:</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="Table (scroll for more)"><table><thead><tr><th>Console</th><th>Image</th><th>Stability</th></tr></thead><tbody>
<tr><td>PS5 Pro</td><td>Upscaled from 1440p with PSSR; looks like native 4K</td><td>Near-perfect 30fps</td></tr>
<tr><td>PS5</td><td>1440p internal, upscaled</td><td>Dips to 23fps in explosions</td></tr>
<tr><td>Xbox Series X</td><td>Similar to PS5</td><td>Dips in chases and explosions</td></tr>
<tr><td>Xbox Series S</td><td>720p internal, upscaled to 1080p</td><td>Often 25 to 30fps, with drops to 20</td></tr>
</tbody></table></div>
<p>Digital Foundry calls Series S the hardest version to recommend. On Xbox One, see <a href="ps4-xbox-one.html">cloud play</a>.</p>
<h2>Is a PS5 Pro worth it just for this?</h2>
<p>You gain sharpness and stability, not frame rate: the target is still 30. If you already own a PS5 or Series X, the game holds up well.</p>""",
 sources=[("https://kotaku.com/gta-6-30-fps-confirmed-ps5-pro-pssr-xbox-cloud-streaming-2000755517", "Kotaku: GTA 6 targets 30fps, PS5 Pro PSSR and Xbox Cloud (Nov 10, 2026)"),
          ("https://www.altchar.com/game-news/gta-vi-dips-as-low-as-23fps-on-base-ps5-in-heavy-action-digital-foundry-finds-aJybE7x7IsZa", "AltChar: Digital Foundry's PS5 analysis"),
          ("https://www.purexbox.com/news/2026/11/three-big-takeaways-from-digital-foundrys-gta-6-analysis-for-xbox-series-xs", "Pure Xbox: Digital Foundry on Xbox Series X|S"),
          (VANDAL_LIVE, "Vandal (Spanish): GTA 6 launch live coverage")],
 related=["issues/ps4-xbox-one.html", "issues/download-size.html", "pc-online/gta-6-pc.html"]),

dict(es="problemas/xbox-one-ps4.html", en="issues/ps4-xbox-one.html",
 title="Can You Play GTA 6 on PS4 or Xbox One? Cloud Gaming Explained",
 h1="Can you play GTA 6 on PS4 or Xbox One?",
 desc="GTA 6 has no PS4 or Xbox One version. Xbox One owners can stream it with Xbox Cloud Gaming; PS4 has no option.",
 chip=OK,
 answer="There's no PS4 or Xbox One version. On Xbox One you can stream it through Xbox Cloud Gaming; on PS4 there's no option.",
 body="""<h2>Official platforms</h2>
<p>GTA 6 is out only on PS5 and Xbox Series X|S, as Rockstar's launch announcement says.</p>
<h2>Xbox One: through the cloud</h2>
<p>Rockstar's support site confirms GTA 6 is available through Xbox Cloud Gaming on Xbox Series X|S and Xbox One consoles, using Series S graphics settings. Rockstar only mentions Xbox consoles, not PC or phones, and warns that connection speed can affect performance.</p>
<p>Rockstar doesn't spell out which subscription or purchase is required, and the Xbox Store listing only says “Cloud Gaming on Xbox consoles.” Check on your console before paying.</p>
<h2>PS4</h2>
<p>There's no PS4 version and no cloud option for PS4. Rockstar says the game supports Remote Play, but Remote Play streams from a PS5 you own, so it doesn't help if you only have a PS4.</p>
<p>Thinking of buying it for someone with a PS4? See our <a href="../questions/gta-6-gift-guide.html">GTA 6 gift guide</a>.</p>""",
 sources=[(RS_ED, "Rockstar Support: GTA VI platforms, editions and versions"),
          (NW_LAUNCH, "Rockstar Newswire: Grand Theft Auto VI Now Available (Nov 19, 2026)"),
          ("https://kotaku.com/gta-6-30-fps-confirmed-ps5-pro-pssr-xbox-cloud-streaming-2000755517", "Kotaku: 30fps, PSSR and Xbox Cloud")],
 related=["issues/ps5-pro-vs-ps5-vs-xbox.html", "pc-online/gta-6-pc.html", "issues/download-size.html"]),

dict(es="problemas/psn-caido-inicio-sesion.html", en="issues/psn-down.html",
 title="Is PSN Down for GTA 6? Launch-Day Sign-In Problems Explained",
 h1="Was PSN down at GTA 6 launch? What we know about the sign-in problems",
 desc="Thousands of PSN sign-in and connection reports on GTA 6 launch day. What sources say, what isn't confirmed and what to try.",
 chip=PART,
 answer="On launch day there were thousands of reports of PlayStation Network sign-in and connection problems. Sony hasn't given a cause or linked it to GTA 6, and neither Rockstar nor Microsoft has commented.",
 body="""<h2>What we know</h2>
<ul>
<li><strong>Reports:</strong> on November 19, Downdetector showed spikes of thousands of reports. IBTimes and Digit give different numbers, so we don't quote one.</li>
<li><strong>Symptoms:</strong> sign-in and server connection problems. According to Digit, people trying to sign in saw a “services are busy” message.</li>
<li><strong>Sony's status page:</strong> according to Endgame Tools, it reported degraded gaming and social features in more than 60 countries from 05:33 to 06:04 UTC, and showed no incidents by 11:40 UTC.</li>
</ul>
<h2>What isn't confirmed</h2>
<p>The cause. Digit suggests GTA 6 demand may be behind it, but IBTimes says there's no evidence linking the two. Sony hadn't commented in the sources we checked. These figures and times are from launch day; things may have changed.</p>
<h2>What to try</h2>
<p>These are press recommendations, not official advice: restart your console, install any update the game asks for and wait a while before retrying. Check PlayStation's status page first. Endgame Tools adds that on PS5 the game may be waiting for system software version 26.07-14.23.00; that's a single source, so check your console.</p>
<p>If the game itself won't start, see <a href="not-loading-fixes.html">GTA 6 won't load</a>.</p>""",
 sources=[("https://www.ibtimes.co.uk/gta-vi-launch-psn-login-connection-problems-1833330", "IBTimes UK: PSN sign-in problems on GTA VI launch day (Nov 19, 2026)"),
          ("https://www.digit.in/news/general/playstation-network-down-thousands-of-users-report-login-issues-amid-gta-6-launch.html", "Digit: PSN down, thousands report sign-in issues (Nov 19, 2026)"),
          ("https://endgametools.com/en/gta-6/news/gta-6-launch-day", "Endgame Tools: GTA 6 launch day servers, known issues and updates (Nov 19, 2026)")],
 related=["issues/not-loading-fixes.html", "issues/download-size.html", "questions/play-offline.html"]),

# ---------------------------------------------------------------- PC & ONLINE
dict(es="novedades/gta-6-online.html", en="pc-online/gta-6-online.html",
 reviewed=DEC16,
 title="Does GTA 6 Have Online? No, and Still No Date (December 2026)",
 h1="Does GTA 6 have online? Status as of December 2026",
 desc="GTA 6 still has no online mode as of December 16, 2026. What Rockstar and Take-Two have said, what Kotaku reports about 2027 and what happens to GTA Online.",
 chip=OK,
 answer="No. GTA 6 launched as a single-player experience and, as of December 16, 2026, Rockstar hasn't announced an online mode, a date or a name. Kotaku's sources say it won't arrive before summer 2027 (unconfirmed).",
 body="""<h2>What's confirmed</h2>
<ul>
<li>Take-Two's official pre-order announcement (June 24, 2026) says: “Grand Theft Auto VI features a single-player experience.”</li>
<li>The PlayStation Store describes GTA 6 as a single-player experience.</li>
<li>As of December 3, 2026, two weeks after launch, Rockstar hasn't announced an online mode, a date or a name, per Saffarazzi, Techloy and GTABase. Nothing has changed as of December 16, and all three post-launch updates only fix bugs (see <a href="patch-notes-updates.html">patch notes</a>).</li>
<li>GTA Online (the GTA V one) carries on: Take-Two CEO Strauss Zelnick said in May 2026 that it will remain on sale.</li>
</ul>
<h2>What's rumor</h2>
<p><span class="chip warn">Unconfirmed</span> The latest is a December 9, 2026 Kotaku report based on several anonymous sources: Rockstar reportedly aimed to launch online about six months after the game, possibly as a beta, but significant work remained and it could slip past summer 2027. Rockstar hasn't commented.</p>
<p>Before that, the most specific claim was unofficial: in September 2026, Twitch CEO Dan Clancy told Bloomberg that multiplayer would launch “next year,” meaning 2027, as reported by VGC. According to Techloy (December 2), Clancy later clarified that he doesn't know the date. Rockstar hasn't confirmed anything.</p>
<p>Specific dates you may see (December 2026, a spring beta) come from leakers or press estimates, not Rockstar.</p>
<h2>Change log</h2>
<p>Dec 16, 2026: still no announcement; Kotaku's December 9 report on summer 2027. Dec 4, 2026: still no announcement as of December 3; Clancy's clarification. Nov 20, 2026: added Take-Two's official single-player statement. Nov 19, 2026: the game launches without online.</p>
<p>We'll update this page when there's an official announcement.</p>""",
 sources=[("https://ir.take2games.com/node/32311", "Take-Two: Rockstar Games announces Grand Theft Auto VI pre-orders (June 24, 2026)"),
          ("https://www.videogameschronicle.com/news/twitch-ceo-says-grand-theft-auto-6s-multiplayer-mode-will-launch-next-year/", "VGC: Twitch CEO says GTA 6 multiplayer will launch next year"),
          ("https://www.pushsquare.com/news/2026/11/psa-gta-6-does-not-have-online-multiplayer-at-launch", "Push Square: GTA 6 doesn't have online multiplayer at launch"),
          ("https://wccftech.com/gta-6-november-19-date-holds-take-two-beats-earnings-zelnick-pc-port/", "Wccftech: Take-Two holds the date; Zelnick on PC"),
          ("https://store.playstation.com/es-es/product/EP1004-PPSA01547_00-GTAVISTANDARD001/", "PlayStation Store listing for GTA VI (Spain)"),
          ("https://www.saffarazzi.com/games/gta-6-online-release-date/", "Saffarazzi: GTA 6 Online release date, what we know on December 3, 2026"),
          ("https://www.techloy.com/gta-6-online-release-date/", "Techloy: what Rockstar and Take-Two have said (Dec 2, 2026)"),
          ("https://www.gtabase.com/articles/gta-6/when-is-gta-6-online-coming-out", "GTABase: When is GTA 6 Online coming out?"),
          ("https://kotaku.com/sources-grand-theft-auto-6s-multiplayer-mode-might-not-arrive-until-summer-2027-or-later-2001006683", "Kotaku: GTA 6 Online might not arrive until summer 2027 (Dec 9, 2026; anonymous sources)")],
 related=["questions/co-op.html", "pc-online/gta-6-pc.html", "pc-online/gta-plus.html"]),

dict(es="novedades/gta-6-pc.html", en="pc-online/gta-6-pc.html",
 title="GTA 6 PC Release Date: What Take-Two Has Said and Past Precedent",
 h1="When is GTA 6 coming to PC?",
 desc="GTA 6 has no announced PC version. What Take-Two has said, and how long GTA IV, GTA V and Red Dead Redemption 2 took to reach PC.",
 chip=OK,
 answer="There's no date or announcement. Take-Two has only said the game is announced for consoles and that its big titles tend to reach every platform eventually.",
 body="""<h2>What Take-Two has said</h2>
<p>In May 2026, Strauss Zelnick explained that Rockstar had only announced GTA 6 for consoles. He also said PC is a big market and that most of the company's hits end up on all platforms over time.</p>
<h2>What the launch announcements say</h2>
<p>Take-Two's November 19, 2026 release and Rockstar's Newswire both announce the game for PlayStation 5 and Xbox Series X|S only, with no mention of PC.</p>
<h2>Precedent</h2>
<ul>
<li><strong>GTA IV:</strong> reached PC about seven months after consoles (April and December 2008).</li>
<li><strong>GTA V:</strong> about 19 months later.</li>
<li><strong>Red Dead Redemption 2:</strong> October 2018 on consoles, PC on November 5, 2019, about a year later.</li>
</ul>
<p>That isn't a prediction, just how Rockstar has handled it before.</p>
<h2>Watch out for scams</h2>
<p>There is no PC version. Any download claiming otherwise is fake and may contain malware.</p>
<h2>Change log</h2>
<p>Nov 20, 2026: added Take-Two's official availability release, which names only PS5 and Xbox Series X|S. Nov 19, 2026: the game launches on PS5 and Xbox Series only.</p>
<p>Meanwhile, see <a href="../issues/ps5-pro-vs-ps5-vs-xbox.html">which console runs it best</a>.</p>""",
 sources=[("https://www.take2games.com/ir/news/rockstar-games-announces-grand-theft-auto-vi-now-available", "Take-Two: Rockstar Games announces Grand Theft Auto VI is now available (Nov 19, 2026)"),
          (NW_LAUNCH, "Rockstar Newswire: Grand Theft Auto VI Now Available (Nov 19, 2026)"),
          ("https://wccftech.com/gta-6-november-19-date-holds-take-two-beats-earnings-zelnick-pc-port/", "Wccftech: Take-Two holds the date; Zelnick on PC"),
          ("https://www.digitalcitizen.life/gta-6-keeps-november-19-release-date-as-take-two-stays-quiet-on-pc-version/", "Digital Citizen: Take-Two stays quiet on a PC version"),
          ("https://www.gamespot.com/articles/red-dead-redemption-2-coming-to-pc-google-stadia-s/1100-6470338", "GameSpot: Red Dead Redemption 2 is coming to PC")],
 related=["pc-online/mods.html", "pc-online/gta-6-online.html", "issues/ps5-pro-vs-ps5-vs-xbox.html"]),

dict(es="novedades/precio-ediciones.html", en="pc-online/price-editions.html",
 title="How Much Is GTA 6? $79.99 Standard, $99.99 Ultimate Edition",
 h1="How much is GTA 6? Standard vs Ultimate Edition",
 desc="GTA 6 costs $79.99 for the Standard Edition and $99.99 for the Ultimate Edition. What Ultimate adds, the physical copy and pre-order bonuses.",
 chip=OK,
 reviewed=("2026-12-06", "Reviewed December 6, 2026"),
 answer="How much is GTA 6? In the US the Standard Edition costs $79.99 and the Ultimate Edition $99.99, according to Take-Two's pre-order announcement. In Spain the stores list €79.99 and €99.99.",
 body="""<h2>GTA 6 price at a glance</h2>
<table>
<thead><tr><th>Edition</th><th>US price</th><th>Spain (stores)</th><th>Format</th></tr></thead>
<tbody>
<tr><td>Standard</td><td>$79.99</td><td>€79.99</td><td>Digital, or a physical box with a download code</td></tr>
<tr><td>Ultimate</td><td>$99.99</td><td>€99.99</td><td>Digital only</td></tr>
</tbody>
</table>
<p>GTA 6 is sold for PS5 and Xbox Series X|S only. There is no PC edition, so no PC price: see <a href="gta-6-pc.html">is GTA 6 on PC?</a> We haven't verified prices for other countries, so check your local store.</p>
<h2>Editions</h2>
<ul>
<li><strong>Standard ($79.99):</strong> the game. Sold digitally and as a physical box with a download code (no disc).</li>
<li><strong>Ultimate ($99.99):</strong> digital only. Standard owners can buy the Ultimate Edition Upgrade separately at any time.</li>
</ul>
<h2>What the Ultimate Edition adds</h2>
<p>Rockstar lists, among other items: the '95 Grotti Cheetah, the Hawk &amp; Little Morgan revolvers, personalized weapon variants, Jason's safehouse vehicles, the '67 Vapid Dominator Buggy, the Shitzu Squalo speedboat, the Rideout Customs and One-Eyed Willie's mod shops, Sara's Unisex Salon, the Stock 305 clothing store, the Electric Fang tattoo parlor, the PTT Youngin$ compound and a classic car collection. Rockstar says the bonuses are spread across the story, with new items in each chapter.</p>
<h2>Pre-order bonuses</h2>
<p>Digital purchases before November 20, 2026 included the Vintage Vice City Pack ('55 Vapid Stanier sedan and garage, outfits and hairstyles, an exclusive weapon pattern) and a month of GTA+. Physical pre-orders included the Vintage Vice City Pack but not GTA+. Rockstar's launch post called November 19 the last day.</p>
<h2>Rating</h2>
<p>Rockstar's posts list these content descriptors: Blood and Gore, Intense Violence, Mature Humor, Nudity, Strong Language, Strong Sexual Content, Use of Drugs and Alcohol, plus In-Game Purchases. In Europe it's rated PEGI 18. What that means and how to set limits on the console: <a href="../questions/gta-6-for-parents.html">is GTA 6 OK for kids?</a></p>
<p>Buying it as a gift? See our <a href="../questions/gta-6-gift-guide.html">GTA 6 gift guide</a> first.</p>
<p>Playing without a connection? See <a href="../questions/play-offline.html">can you play GTA 6 offline?</a> Want to know how much the extras are worth? See <a href="gta-plus.html">what GTA+ includes</a>.</p>
<p>Prices can change with sales. Always check the current price in the store.</p>""",
 sources=[("https://ir.take2games.com/node/32311", "Take-Two: Grand Theft Auto VI pre-orders announcement (June 24, 2026)"),
          (RS_ED, "Rockstar Support: GTA VI platforms, editions and versions"),
          (NW_LAUNCH, "Rockstar Newswire: Grand Theft Auto VI Now Available (Nov 19, 2026)"),
          ("https://store.playstation.com/es-es/product/EP1004-PPSA01547_00-GTAVISTANDARD001/", "PlayStation Store listing for GTA VI (Spain, PEGI rating)")],
 related=["pc-online/gta-plus.html", "issues/physical-edition-no-disc.html", "money/fastest-car.html"]),

dict(es="novedades/gta-plus.html", en="pc-online/gta-plus.html",
 title="GTA Plus in GTA 6: What It Includes and the Free Month",
 h1="What does GTA+ include in GTA 6?",
 desc="GTA Plus in GTA 6: what the membership includes (exclusive Elegy, Crosstown garage, free transit), how the free month works and if it is worth it.",
 chip=OK, reviewed=("2026-12-08", "Reviewed December 8, 2026"),
 answer="GTA Plus (GTA+) is Rockstar's monthly membership, and Rockstar confirmed it now includes GTA 6 bonuses. According to Vandal's launch coverage, they include an exclusive Elegy, a Crosstown garage with an armory, Scooter Bros Premium, free public transit and 10% off vehicle sales. Digital purchases before November 20, 2026 included a free month.",
 body="""<h2>Member benefits, per Vandal</h2>
<ul>
<li>An exclusive '90 Annis Elegy with custom bodywork.</li>
<li>A Crosstown garage with an armory and a place to sell stolen goods directly.</li>
<li>Scooter Bros Premium.</li>
<li>Free rides on Leonida's public transit.</li>
<li>10% on vehicle sales, plus similar discounts at several Leonida stores (Vandal doesn't say which).</li>
</ul>
<p>Rockstar's November 19 launch post confirms GTA+ “now contains GTAVI bonuses for Members” but doesn't list them, so the details above rely on Vandal.</p>
<h2>The free month with purchase</h2>
<p>According to Rockstar, digital purchases before November 20, 2026 included one month of GTA+. On Xbox, the store listing we checked gives 180 days from the pre-order to redeem it. After that it renews as a paid membership, so check auto-renewal in your account if you don't want to keep it.</p>
<h2>Is it worth it?</h2>
<p>You don't need it for the story. It saves time with the garage and getting around. If you're unsure, start without it and see <a href="../money/make-money.html">how to make money early</a>.</p>
<h2>What we know and what we don't</h2>
<p><span class="chip warn">Unconfirmed</span> Rockstar said on November 19 that GTA+ now includes GTA 6 bonuses but did not list them, so the list above relies on Vandal. We have not verified the monthly price in Spain: check your console store before paying.</p>
<h2>How to avoid paying by accident</h2>
<p>If you used the included month, turn off auto-renewal in your PlayStation or Xbox subscription settings before it ends. See also <a href="price-editions.html">GTA 6 price and editions</a>.</p>
<h2>You might also like</h2>
<ul>
<li><a href="../money/keep-cars-garages.html">How to keep a stolen car</a>, to compare with the GTA+ garage.</li>
<li><a href="../questions/buy-houses.html">Buying houses and businesses</a>.</li>
<li><a href="gta-6-online.html">Does GTA 6 have online?</a> GTA+ is not an online mode.</li>
</ul>""",
 sources=[(NW_LAUNCH, "Rockstar Newswire: Grand Theft Auto VI Now Available (Nov 19, 2026)"),
          (RS_ED, "Rockstar Support: GTA VI platforms, editions and versions"),
          (VANDAL_LIVE, "Vandal (Spanish): GTA 6 launch live coverage, GTA+ details"),
          ("https://www.xbox.com/es-es/games/store/grand-theft-auto-vi/9p3h4968grsm", "Xbox Store listing for GTA VI (Spain)")],
 related=["pc-online/price-editions.html", "questions/buy-houses.html", "money/make-money.html"]),

dict(es="novedades/actualizaciones-parches.html", en="pc-online/patch-notes-updates.html",
 reviewed=DEC31,
 title="GTA 6 Patch Notes: Update 1.003.001 (December 8) and Every Fix",
 h1="GTA 6 patch notes: what each update fixes",
 desc="Official GTA 6 patch notes: update 01.003.001 from December 8, which unblocks three missions, and 01.003.000 from November 30 with 100+ fixes.",
 chip=OK,
 answer="The latest is 01.003.001, released December 8, 2026. Per Rockstar's official notes, it unblocks three story missions (Fully Catered, Power Play and The Cartel Heist) and fixes autosaves, Wanted levels and several graphics bugs, with no new content. The one before, 01.003.000 on November 30, brought 100+ fixes. As of December 31, 2026 there is no later one; the January 4 date going around is press speculation (Game Rant, December 26), not a Rockstar announcement.",
 body="""<h2>Every update so far</h2>
<div class="table-wrap" tabindex="0" role="region" aria-label="Table (scroll for more)">
<table>
<thead><tr><th>Version</th><th>Date</th><th>What it does</th></tr></thead>
<tbody>
<tr><td>01.003.001 (1.0.3.1 on Xbox)</td><td>Dec 8, 2026</td><td>Three missions unblocked and 10 general fixes, no new content. Latest as of December 16.</td></tr>
<tr><td>01.003.000 (1.0.3.0 on Xbox; Rockstar calls it Title Update 930.087.001)</td><td>Nov 30, 2026</td><td>100+ fixes, no new content.</td></tr>
<tr><td>01.002.002 (1.0.2.2 on Xbox)</td><td>Nov 23, 2026</td><td>First post-launch update: seven fixes.</td></tr>
<tr><td>01.002.001</td><td>Nov 16, 2026</td><td>Pre-launch, no notes.</td></tr>
<tr><td>01.002.000</td><td>Nov 13, 2026</td><td>Pre-launch, mandatory on PS5, no notes.</td></tr>
</tbody>
</table>
</div>
<p>The official notes are on Rockstar Support (links under Sources). Outlets count between 100 and 120 fixes in the November 30 notes depending on how they group lines; TalkEsport counts 117.</p>
<h2>What 01.003.001 fixes (December 8)</h2>
<p>Rockstar added it to the same notes page as the November 30 update. The headline fixes are three story missions that could block progress:</p>
<ul>
<li><strong>Fully Catered:</strong> a duplicate entry in the mission list and a crash on completion.</li>
<li><strong>Power Play:</strong> not being able to photograph the objective items or flip the whiteboard.</li>
<li><strong>The Cartel Heist:</strong> explosive bags missing from the van after dying during the mission.</li>
</ul>
<p>It also fixes autosaves not working as expected (see <a href="../questions/how-to-save.html">how to save</a>), Wanted levels not being applied correctly, invisible or merged player models, getting stuck in Joey's Mod Shop, clipping through the map when using the phone, the heat haze effect, LOD pop-in, wrong Store Page links and in-game text issues across languages.</p>
<p><strong>Size:</strong> about 612 MB on PS5 and 1.77 GB on Xbox Series, according to Insider Gaming (Rockstar doesn't publish sizes).</p>
<h2>What 01.003.000 fixes (November 30)</h2>
<ul>
<li><strong>Story:</strong> progress blockers in every chapter, story missions not appearing and optional missions getting stuck. Time of day now advances in Chapter 2. If the Fully Catered mission showed up twice and couldn't be completed, Rockstar says restarting the game after the patch fixes it.</li>
<li><strong>Stability:</strong> a large number of crashes, black-screen lockups and audio problems.</li>
<li><strong>Weather:</strong> weather getting stuck or changing too fast.</li>
<li><strong>Police:</strong> Wanted levels rising, falling or applying with no witnesses. More in <a href="../questions/lose-wanted-level.html">how to lose the cops</a>.</li>
<li><strong>Money and stores:</strong> BuckMe interest not being paid (see <a href="../money/buckme-bank.html">BuckMe bank</a>), wrong store prices, missing clerks, stores staying closed too long or not closing after a robbery, unavailable Pay 'n' Sprays and owned clothing vanishing from the wardrobe.</li>
<li><strong>Phone:</strong> getting stuck in first person after using the phone, not being able to take it out or put it away, every app showing as unavailable and a camera gallery showing as full.</li>
<li><strong>Saving:</strong> the "unable to autosave" warning appearing for no reason.</li>
<li><strong>GPS:</strong> early turn prompts and routes to the wrong destination.</li>
<li><strong>Vehicles:</strong> unrealistic damage with the reduced-damage setting on, cars falling through the ground and bumpers coming off too easily.</li>
<li><strong>Graphics:</strong> flickering shadows, ghosting and jagged edges around characters, texture issues, and grass, water or lighting popping in.</li>
<li><strong>Xbox Series X|S:</strong> fixes an incorrect frame rate after resuming the game. VGC and Final Weapon say this ends the Quick Resume trick that ran the game at 60 fps.</li>
</ul>
<p><strong>Size:</strong> Rockstar doesn't publish it. VGC says just over 1 GB; Vice and Rockstar Intel, as summarized by Cut.Pro, list 1.18 GB on PS5 and 2.34 GB on Xbox.</p>
<h2>What 01.002.002 fixed (November 23)</h2>
<ul>
<li>Several crashes.</li>
<li>Weather not changing for long periods.</li>
<li>Autosave not working correctly (see <a href="../questions/how-to-save.html">how to save</a>).</li>
<li>Phone calls not triggering, including ones that advance the story or unlock missions.</li>
<li>Not being able to lose your Wanted Level.</li>
<li>The gym deadlift bar being unusable.</li>
<li>Partners not handing over loot bags to sell to fences.</li>
</ul>
<p>It was about 604 MB on PS5 and 1.6 GB on Xbox, according to Exputer (Rockstar doesn't publish sizes).</p>
<h2>What's not in the notes</h2>
<p>None of the notes mention infinite-money glitches or new content. According to Cut.Pro, as of November 30 nobody had confirmed whether the circulating money glitch still works after 01.003.000.</p>
<h2>Is another update coming?</h2>
<p>Rockstar doesn't announce updates in advance. The leak reported by El Informador on December 1 pointed to December 7, and the update arrived on December 8. As of December 16 there's no date for the next one; we'll add it here when it lands.</p>
<h2>What to do</h2>
<p>Install pending updates before you play. If the game won't start, see <a href="../issues/not-loading-fixes.html">GTA 6 won't load</a>, and for space, <a href="../issues/download-size.html">GTA 6 download size</a>.</p>
<h2>Change log</h2>
<p>Dec 16, 2026: official notes for 01.003.001 (December 8). Dec 4, 2026: official notes for 01.002.002 and 01.003.000. Nov 20, 2026: page created with the pre-launch updates.</p>""",
 sources=[("https://support.rockstargames.com/articles/2Xfk96a8GyQSMKFrogTzNL/gtavi-title-update-930-087-001-notes-ps5-xbox-series-x-or-s", "Rockstar Support: GTAVI Title Update 930.087.001 notes (Nov 30, 2026)"),
          ("https://support.rockstargames.com/articles/sN5pEdFYZdlvijKXd6xpJ/grand-theft-auto-vi-launch-updates-ps5-xbox-series-x-or-s", "Rockstar Support: Grand Theft Auto VI launch updates (Nov 23, 2026)"),
          ("https://videogameschronicle.com/news/gta-6-has-a-new-update-which-fixes-around-120-bugs-and-other-issues", "VGC: GTA 6 has a new update which fixes around 120 bugs"),
          ("https://www.talkesport.com/gta-6/gta-6-title-update-930-087-001-patch-notes/", "TalkEsport: the 117 entries in the notes, by section"),
          ("https://finalweapon.net/2026/11/30/grand-theft-auto-vi-title-update-930-087-001-patch-notes/", "Final Weapon: update fixes the Quick Resume trick"),
          ("https://cut.pro/es/blog/gta-6-actualizacion-01-003-000-notas-parche-2026", "Cut.Pro (Spanish): 01.003.000 notes, sizes and what it doesn't fix"),
          ("https://exputer.com/?p=446495", "Exputer: GTA 6's first post-launch update (Nov 23, 2026)"),
          ("https://www.gtaboom.com/gta-6-update-1-002-002-autosave-story-call-fixes-1b03", "GTA Boom: pre-launch versions 1.002.000 and 1.002.001"),
          ("https://www.informador.mx/entretenimiento/gta-6-filtran-la-fecha-de-su-proxima-actualizacion-tras-el-parche-1.003-20261201-0072.html", "El Informador (Spanish): leaked December 7 update (unconfirmed)"),
          ("https://insider-gaming.com/gta-6-december-8-update-full-patch-notes-download-size/", "Insider Gaming: December 8 update notes and download size")],
 related=["issues/not-loading-fixes.html", "money/buckme-bank.html", "pc-online/gta-6-online.html"]),
dict(es="novedades/mods.html", en="pc-online/mods.html",
 title="GTA 6 Mods: What Rockstar Allows and Bans",
 h1="Will GTA 6 have mods? What Rockstar's rules say",
 desc="GTA 6 mods: no official mod tools or PC version yet. What Rockstar's mod guidelines allow and ban, and what's known about console mods.",
 chip=PART,
 answer="GTA 6 mods: as of December 12, 2026 there are no official mod tools and no PC version. What exists are the mod guidelines Rockstar updated in September for all its games: they tolerate single-player, offline, non-commercial mods and restrict expanding the story, porting games or mixing titles.",
 body="""<h2>What's allowed</h2>
<p>According to press coverage, the guidelines accept single-player, offline, non-commercial projects that respect third-party intellectual property. Take-Two has said that, in general, it doesn't take legal action against that kind of project in its PC games.</p>
<h2>What's restricted</h2>
<ul>
<li>Expanding or replacing official missions and story.</li>
<li>Unofficial ports and mash-ups between games in the series.</li>
<li>Paid and multiplayer mods, which are steered toward the official creator platform built on FiveM.</li>
</ul>
<h2>And GTA 6?</h2>
<p>The guidelines are company-wide and aren't an announcement of mod tools for GTA 6. The game is only on PS5 and Xbox Series X|S; for PC, see <a href="gta-6-pc.html">when GTA 6 is coming to PC</a>. We haven't found a Rockstar text specific to GTA 6 mods.</p>
<h2>Other things the guidelines ban</h2>
<p>According to Power Up Gaming's summary (Sept 28, 2026, which doesn't link Rockstar's original document), the guidelines also rule out:</p>
<ul>
<li>Using third-party copyrighted material, real people's likeness or voice, or reusing Rockstar's voice performances.</li>
<li>Porting the game to consoles or platforms where Rockstar hasn't released it.</li>
<li>Charging for a mod outside the official creator platform, and adding gambling, loot boxes, crypto or third-party ads.</li>
<li>Explicit sexual content, violent extremism or threats.</li>
</ul>
<p>It isn't a blanket ban on mods nor a modding licence: the Terms of Service and the creator platform licence still apply. How it affects FiveM role-play servers remains unclear.</p>
<h2>Will GTA 6 be moddable on console?</h2>
<p><span class="chip warn">Unconfirmed</span> A leak reported by GamingBible (Feb 12, 2026, no original source) suggests GTA 6 could support console mods thanks to a rumoured PC-hybrid Xbox; neither Rockstar nor Microsoft has confirmed it, and the outlet itself calls it "very unlikely" from Rockstar. Today, on PS5 and Xbox Series X|S, there is no official way to install mods.</p>
<h2>The "GTA 6 mods" you see online</h2>
<p>The ones on mod sites, such as the "GTA VI" tag on <a href="https://www.gta5-mods.com/all/tags/gta-vi/most-downloaded" rel="noopener" target="_blank">GTA5-Mods</a>, are GTA 5 PC mods with a GTA 6 theme, not mods for the new game. Download only from well-known sites. If you want in-game advantages, see <a href="../questions/cheats.html">GTA 6 cheats</a>.</p>
<p class="small">Reviewed on December 12, 2026.</p>""",
 sources=[("https://www.invenglobal.com/articles/26384/no-exception-for-gta-6-rockstar-releases-mod-guidelines-across-all-titles", "Inven Global: No exception for GTA 6, Rockstar releases mod guidelines across all titles"),
          ("https://games.gg/news/rockstar-tightens-mod-rules-gta-6/", "games.gg: Rockstar tightens mod rules"),
          ("https://powerupgaming.co.uk/2026/09/28/rockstar-announces-major-modding-restrictions-ahead-of-gta-6-heres-what-we-know/", "Power Up Gaming: Rockstar announces major modding restrictions (Sept 28, 2026)"),
          ("https://www.gamingbible.com/news/gta-6-mods-console-real-new-leak-122220-20260212", "GamingBible: GTA 6 console mods leak (unconfirmed)"),
          ("https://www.pcgamer.com/au/rockstar-is-talking-with-openiv-developer-issues-new-statement-on-mods", "PC Gamer: Rockstar talks with the OpenIV developer, issues new statement on mods")],
 related=["pc-online/gta-6-pc.html", "questions/cheats.html", "pc-online/gta-6-online.html"]),

# ---------------------------------------------------------------- LEONIDA
dict(es="lugares/protagonistas.html", en="leonida/characters.html",
 title="Jason Duval and Lucia Caminos: Who Are GTA 6's Protagonists?",
 h1="Who are Jason and Lucia, GTA 6's protagonists?",
 desc="Who Jason Duval and Lucia Caminos are according to Rockstar, and the other official characters in GTA 6.",
 chip=OK,
 answer="Jason Duval is a military veteran doing jobs for drug runners in the Keys; Lucia Caminos is fresh out of prison. Together they try to get ahead in Leonida.",
 body="""<h2>Jason Duval</h2>
<ul>
<li><strong>Background:</strong> grew up around grifters and crooks.</li>
<li><strong>Past:</strong> served in the military.</li>
<li><strong>Now:</strong> lives in the Leonida Keys, working for local drug runners.</li>
<li><strong>What he wants:</strong> a quiet life, which he never gets.</li>
</ul>
<p>Rockstar frames meeting Lucia as a turn that could be the best or worst thing to happen to him.</p>
<h2>Lucia Caminos</h2>
<ul>
<li><strong>Background:</strong> her family is from Liberty City; her father taught her to fight as a kid.</li>
<li><strong>Past:</strong> ended up in prison in Leonida for protecting her family, and got out by sheer luck.</li>
<li><strong>What she wants:</strong> the better life she and her mother hoped for. She sees a way out in Jason.</li>
</ul>
<p>How they get along during the game partly depends on you: see <a href="../questions/endings-choices.html">endings and choices</a>.</p>
<h2>Other official characters</h2>
<p>Rockstar also introduces Cal Hampton, Boobie Ike, Dre'Quan Priest, Real Dimez, Raul Bautista and Brian Heder.</p>""",
 sources=[("https://www.rockstargames.com/VI/only-in-leonida", "Rockstar Games: Only in Leonida (official site)"),
          ("https://www.gamesradar.com/games/grand-theft-auto/gta-6s-lucia-and-jason-get-full-names-and-backstories-as-trailer-2-drops-and-rockstar-shares-loads-more-details-about-its-protagonists", "GamesRadar: Lucia and Jason get full names and backstories")],
 related=["leonida/map-leonida.html", "questions/switch-characters.html", "questions/endings-choices.html"]),

dict(es="lugares/mapa-leonida.html", en="leonida/map-leonida.html",
 title="GTA 6 Map: The Six Regions of Leonida and Vice City",
 h1="What is the GTA 6 map like? The regions of Leonida",
 desc="GTA 6 is set in Leonida, a fictional state inspired by Florida. Its six official regions and the real places the press compares them to.",
 chip=OK,
 answer="GTA 6 is set in Leonida, a fictional state inspired by Florida. Rockstar presents six regions: Vice City, Leonida Keys, Grassrivers, Port Gellhorn, Ambrosia and Mount Kalaga.",
 body="""<h2>The six official regions</h2>
<p>Rockstar's descriptions, as reported by Game Informer in May 2025, summarized:</p>
<ul>
<li><strong>Vice City:</strong> the big city, where luxury, hustle and greed come together.</li>
<li><strong>Leonida Keys:</strong> islands with dangerous waters.</li>
<li><strong>Grassrivers:</strong> wetlands with predators deadlier than gators.</li>
<li><strong>Port Gellhorn:</strong> parking lots fueled by cheap beer, painkillers and gas-station energy drinks.</li>
<li><strong>Ambrosia:</strong> the heartland of Leonida, with old-fashioned values.</li>
<li><strong>Mount Kalaga:</strong> a national park for hunting, fishing and off-roading.</li>
</ul>
<h2>What the official map shows</h2>
<p>The map poster Rockstar published on the official GTA VI site divides Leonida into five counties: Lummox, Kelly, Leonard, Vice-Dale and Mariana. According to that map:</p>
<ul>
<li><strong>Vice City</strong> sits on the east coast in Vice-Dale County, with Vice Beach across the bay.</li>
<li><strong>Port Gellhorn</strong> is on the west coast.</li>
<li><strong>Ambrosia</strong> is in the middle of the state.</li>
<li><strong>Mount Kalaga National Park</strong> covers the north, in Lummox County.</li>
<li><strong>Grassrivers</strong> lies to the south, between Kelly and Mariana counties.</li>
<li><strong>Leonida Keys</strong>: the island chain to the south, including Key Lento.</li>
</ul>
<h2>Is Vice City Miami?</h2>
<p>Rockstar never names Florida. Outlets such as PC Gamer compare Vice City to Miami, the Leonida Keys to the Florida Keys and Grassrivers to the Everglades, but those are the press's comparisons. We haven't found reliable equivalents for Port Gellhorn, Ambrosia or Mount Kalaga.</p>
<p>GTA 6's Vice City is set in the present day, not the 1980s of 2002's Vice City. Want to know who lives here? Meet the <a href="characters.html">protagonists</a>.</p>""",
 sources=[("https://www.rockstargames.com/VI/only-in-leonida", "Rockstar Games: Only in Leonida (official site)"),
          ("https://www.rockstargames.com/VI/media", "Rockstar Games: official Leonida map poster (Media & Artwork)"),
          ("https://gameinformer.com/2025/05/06/rockstar-shows-off-six-major-areas-of-vice-city-in-grand-theft-auto-vi", "Game Informer: Rockstar shows off six major areas in GTA VI"),
          ("https://www.pcgamer.com/games/grand-theft-auto/gta6-map", "PC Gamer: GTA 6 map")],
 related=["leonida/characters.html", "leonida/radio-stations.html", "money/fastest-car.html"]),

dict(es="lugares/emisoras-radio.html", en="leonida/radio-stations.html",
 title="GTA 6 Radio Stations: The Six Rockstar Has Revealed",
 h1="What radio stations are in GTA 6?",
 desc="Rockstar revealed six GTA 6 radio stations on October 8, 2026. Genres, hosts, podcasts and what's still unconfirmed.",
 chip=PART,
 answer="Rockstar has officially revealed six stations: Flash FM, Cocoteo FM, Back Country Radio, AfroBank FM, The Chamber 106.6 and Dirty South Classics. The full lineup hasn't been confirmed.",
 body="""<h2>The six revealed stations</h2>
<p>Announced on Rockstar Newswire on October 8, 2026:</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="Table (scroll for more)"><table><thead><tr><th>Station</th><th>Genre</th><th>Hosts</th></tr></thead><tbody>
<tr><td>Flash FM</td><td>Pop</td><td>Robyn and Alex</td></tr>
<tr><td>Cocoteo FM</td><td>Modern Latin</td><td>El Martillo and La Gata</td></tr>
<tr><td>Back Country Radio</td><td>Country</td><td>MW and Delta Dawne</td></tr>
<tr><td>AfroBank FM</td><td>African music</td><td>Burna and Palmsy</td></tr>
<tr><td>The Chamber 106.6</td><td>Metal</td><td>DJ Kerry and DJ Tom</td></tr>
<tr><td>Dirty South Classics</td><td>Southern rap and hip-hop</td><td>Trick and Trina</td></tr>
</tbody></table></div>
<p>Rockstar also says GTA 6 adds on-demand podcasts for the first time, playable in vehicles or on foot through in-game headphones and earbuds, and that <em>Grand Theft Auto VI: The Album</em> has 34 original tracks.</p>
<h2>What isn't confirmed</h2>
<p>Lists of more than 20 stations come from leaks. GTABase's database lists 21, but it says the full soundtrack and per-station tracklists haven't been officially revealed, and it doesn't separate confirmed names from leaked ones. So we don't count the rest until a reliable source confirms them.</p>""",
 sources=[("https://www.rockstargames.com/newswire/article/o3982oa93a23k4/the-music-of-grand-theft-auto-vi-in-game-radio-stations", "Rockstar Newswire: The Music of Grand Theft Auto VI, In-Game Radio Stations (Oct 8, 2026)"),
          ("https://www.gtabase.com/gta-6/radio-stations/", "GTABase: GTA 6 radio stations (checked Nov 20, 2026; undated)"),
          ("https://www.dexerto.com/gta/gta-6-radio-stations-revealed-and-you-can-listen-to-them-now-3417185/", "Dexerto: GTA 6 radio stations revealed"),
          ("https://shacknews.com/article/150944/gta-6-radio-stations", "Shacknews: GTA 6 radio stations")],
 related=["leonida/map-leonida.html", "leonida/characters.html", "pc-online/price-editions.html"]),
]

# ---------------------------------------------------------------- actualización 20/11/2026 (tarde)
import trucos_datos as _T

_A = {a["en"]: a for a in ARTICULOS}

_A["questions/cheats.html"].update(
 title="GTA 6 Cheats for PS5 and Xbox: All Codes and How to Unlock Them",
 h1="Does GTA 6 have cheats? All codes and how to unlock them",
 desc=f"All 61 GTA 6 cheats with their unlock requirements, plus the {_T.CONOCIDOS} codes found so far for PS5 and Xbox: money, infinite ammo, body armor and more.",
 chip=PART,
 answer=f"Yes, 61 of them, with the same codes on PS5 and Xbox. They only work after you beat the story and meet each cheat's own requirement. As of December 16, {_T.CONOCIDOS} codes are known (7 of them published only by PC Gamer); all 61 cheats and their requirements are below.",
 reviewed=DEC16,
 body=f"""<p>This is the big change from earlier GTA games: cheats aren't available from the start. PowerPyx, Red Bull and Vandal agree that they unlock after you complete the main story and that each one also has its own requirement, listed under Progress &gt; Cheats. Enter a code before that and nothing happens.</p>
<p>According to Red Bull, the game counts what you've already done during the story, so some cheats may be ready the moment the credits roll. It pays to work on the requirements as you play.</p>
<h2>How to enter a cheat</h2>
<ol>
<li>Press up on the d-pad to pull out your phone.</li>
<li>Hold L1 and press R1 (on Xbox, hold LB and press RB).</li>
<li>Enter the cheat's d-pad sequence.</li>
</ol>
<p>Codes only use the d-pad, so they're identical on PS5 and Xbox. Several look alike (the ammo cheats share an opening, and vehicle spawns all start with ← ↑ → ↓): one wrong press gets you a different cheat or none.</p>
<h2>What you give up</h2>
<ul>
<li>Trophies and achievements are disabled.</li>
<li>Saving is disabled until you quit and reload (see <a href="how-to-save.html">how to save</a>). Save before you use them.</li>
</ul>
<h2>All 61 cheats and how to unlock each one</h2>
<p>There are 10 player cheats, 11 combat cheats, 21 vehicle spawns, 3 environment cheats and 16 screen filters. All three guides agree on the requirements; as of December 16, {_T.CONOCIDOS} codes are known. The first 19 appeared between November 18 and 20; the other 7 are only published by PC Gamer (list updated November 30) and we haven't seen them elsewhere, so they're marked as single source. Unless noted, a code appears in all three original guides. “Not found yet” means the requirement is official but nobody has published the sequence.</p>
{_T.tablas("en")}
<h2>Watch out for fake lists</h2>
<ul>
<li><strong>There are no phone-number cheats.</strong> Red Bull says “GTA 6 cheat phone numbers” lists are GTA V codes with a new label; they don't work in GTA 6.</li>
<li><strong>Safe combinations aren't cheats and aren't fixed.</strong> GameSpot says they're randomized per playthrough, even if you rob the same store twice, so online “safe code” lists won't help. See how to find them in <a href="../money/make-money.html">how to make money</a>.</li>
</ul>
<p>We'll add the missing codes as reliable sources publish them.</p>""",
 sources=[("https://www.powerpyx.com/gta-6-all-cheats/", "PowerPyx: All GTA 6 cheats (Nov 18, 2026)"),
          ("https://www.redbull.com/int-en/gta-6-cheat-codes", "Red Bull: GTA 6 cheats, all the codes and how to unlock them (Nov 18, 2026)"),
          ("https://vandal.elespanol.com/guias/guia-grand-theft-auto-vi-trucos-consejos-y-secretos/trucos", "Vandal (Spanish): GTA 6 cheats (Nov 20, 2026)"),
          ("https://www.gamespot.com/articles/gta-6-safe-codes-and-robberies-guide/", "GameSpot: GTA 6 safe codes and robberies guide (Nov 18, 2026)"),
          ("https://www.pcgamer.com/games/grand-theft-auto/gta-6-cheats-list/", "PC Gamer: All GTA 6 cheats (updated Nov 30, 2026)")])

_RADIO = [
 ("Flash FM", "Pop", "Robyn and Alex Consani", True), ("Emotion 98.3", "Soft rock (back from 2002's Vice City)", "—", False),
 ("Vice City FM", "'80s pop", "“Weird Al” Yankovic and Brigitte Nielsen", False), ("Stockyard FM", "Indie and dance", "PinkPantheress and The Dare", False),
 ("Dirty South Classics", "Southern rap", "Trick Daddy and Trina", True), ("VCRR", "Modern rap", "JT and DJ Stevie J", False),
 ("Honey FM", "'90s R&amp;B and soul", "Chilli and T-Boz", False), ("Cocoteo FM", "Modern Latin: reggaeton, dembow, bachata", "Bad Bunny (El Martillo) and RaiNao (La Gata)", True),
 ("Radio La Ola", "Latin classics", "Gloria and Emilio Estefan", False), ("Radio On-U", "Laid-back rock", "—", False),
 ("V-Rock", "Classic rock", "Lindsey Buckingham and Michael McDonald", False), ("The Chamber 106.6", "Metal", "Kerry King and Tom Araya", True),
 ("Back Country Radio", "Country", "Morgan Wallen (MW) and Delta Dawne", True), ("Gloriana Blues Radio", "Blues", "Keith Richards and Buddy Guy", False),
 ("Leonida Jazz Radio", "'70s jazz fusion", "—", False), ("Symphony FM", "Classical", "Yuja Wang", False),
 ("Worldwide FM", "World music and jazz (back from GTA V)", "Gilles Peterson", False), ("CircoLoco Records Radio", "Club music", "Seth Troxler and Antonio Carbonaro", False),
 ("AfroBank FM", "African music", "Burna Boy and Palms Trax", True), ("Kaleidoscope FM", "Covers, global pop, Finnish disco", "Jeremy Irons", False),
 ("WKTT", "Talk radio (back from GTA IV)", "Stavros Halkias", False), ("The Wipe", "Talk show about Leonida's oddities", "—", False)]
_rows = "".join(f"<tr><td>{n}{' ★' if o else ''}</td><td>{g}</td><td>{h}</td></tr>" for n, g, h, o in _RADIO)
_A["leonida/radio-stations.html"].update(
 title="GTA 6 Radio Stations: All 22 and the Secret Vault Radio",
 h1="What radio stations are in GTA 6? All 22 and the secret one",
 desc="GTA 6 has 22 radio stations, according to GameSpot, plus the secret Vault Radio. Genres, hosts and how to unlock the hidden station.",
 answer="GameSpot counts 22 stations from playing the game, plus a secret one, The Vault Radio. Rockstar officially revealed six: Flash FM, Cocoteo FM, Back Country Radio, AfroBank FM, The Chamber 106.6 and Dirty South Classics.",
 body=f"""<h2>All 22 stations</h2>
<p>GameSpot, which has been listening in-game since launch, counts 22 stations, the most in the series, plus a secret one. Stations marked ★ are the six Rockstar officially revealed on October 8, 2026; the rest come from GameSpot, so they rest on a single source.</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="Table (scroll for more)"><table><thead><tr><th>Station</th><th>Style</th><th>Hosts (per GameSpot)</th></tr></thead><tbody>{_rows}</tbody></table></div>
<h2>The secret station: The Vault Radio</h2>
<p>According to GameSpot, it unlocks once you reach Vice City: go to The Vault nightclub, roughly in the middle of the city, find a poster with a pink gas mask inside and scan it with your phone. You can then listen to the club's dance and electronic tracks.</p>
<h2>What Rockstar announced</h2>
<p>In its October 8 reveal, Rockstar detailed six stations and their hosts, and said GTA 6 adds on-demand podcasts for the first time, playable in vehicles or on foot through earbuds connected to the in-game phone, plus an official album, <em>Grand Theft Auto VI: The Album</em>, with 34 tracks.</p>
<p>GTABase listed 21 stations before launch without separating confirmed names from leaks; GameSpot's list comes from the released game.</p>""",
 sources=[("https://www.gamespot.com/articles/all-gta-6-radio-stations-and-songs/", "GameSpot: All GTA 6 radio stations and songs (Nov 19, 2026)"),
          ("https://www.rockstargames.com/newswire/article/o3982oa93a23k4/the-music-of-grand-theft-auto-vi-in-game-radio-stations", "Rockstar Newswire: The Music of Grand Theft Auto VI, In-Game Radio Stations (Oct 8, 2026)"),
          ("https://www.gtabase.com/gta-6/radio-stations/", "GTABase: GTA 6 radio stations")])

_m = _A["money/make-money.html"]
_m["body"] = _m["body"].replace("<h2>Other options</h2>", """<h2>How to rob a store without tripping the alarm</h2>
<p>Tips from GameSpot's robbery guide:</p>
<ul>
<li><strong>Check the map first:</strong> every business has a Low, Medium or High security level. Nearly all have an employee, an alarm and cameras.</li>
<li><strong>Crowd first, then the alarm:</strong> smashing displays or doors sets it off. Disable it at a white wall panel, usually in a back room; Focus mode (click both sticks) highlights it.</li>
<li><strong>Cameras:</strong> if you're recorded, find the security room and destroy the footage, or police will identify you when you leave. Or shoot cameras first, ideally with a suppressor.</li>
<li><strong>Use the back door:</strong> the Snap Gun, unlocked through the story, picks locks without tripping the alarm. Your map shows back entrances while you're inside a building.</li>
<li><strong>Safes:</strong> codes are randomized every robbery; look for the code on a guard or nearby. Smaller safes can be picked.</li>
<li><strong>Banks and loan stores:</strong> they pay in marked bills you must sell to a fence, and dye packs explode if you get too far away unless you have a jammer.</li>
<li><strong>Rob as a pair:</strong> in bigger places, the character you're not controlling handles crowd control.</li>
</ul>
<h2>Other options</h2>""", 1)
_m["sources"] = _m["sources"] + [("https://www.gamespot.com/articles/gta-6-safe-codes-and-robberies-guide/", "GameSpot: GTA 6 safe codes and robberies guide (Nov 18, 2026)")]

_CAPS = [("2", "Paradise Lost", ["What's in the Bag?", "Ambulance Chaser", "Play Nurse", "Overnight Charges", "Just Moved In", "Girls' Trip (optional)", "Moses", "New Look", "How Do I Look?", "Got Pills?", "Daily Driver", "Behind on Payments", "Slam Dunk", "Breakfast Run", "Coffee Break (optional)", "Prepare for Vice City", "Afternoon Delight", "Checking Out"]),
 ("3", "Tits Ass Drug Money", ["Welcome to Vice City", "Dealer's Choice", "Meet the Heders", "Dubious Provenance", "Mami Knows Best (optional)", "South Leonida Real Estate", "Tyrone", "Here, Kitty Kitty", "Send Money to Lorena", "Encrypted Hard Drive", "Car Service", "Send More Money to Lorena", "Top Billing", "Boobie Time (optional)", "First Impressions", "Caught Slipping", "Crosstown Traffic", "Credit Check", "Steal the Zorrusso for Randy", "Raul's Next Job (optional, missable)", "Sinfrontera National Bank", "Security Expert", "Heist Planning", "Ride or Die", "Company Property", "The Missing Link", "Safe Word", "Cooties", "Bricked Up", "Hidden Charges", "The Cartel Heist"]),
 ("4", "Vice City, Baby", ["Ocean Beach", "Another Life", "Pool Day", "Company Cars", "Lawyer Up", "It's a Date!", "Party Hard", "Heavy Lifting", "Pay Abe's Fee", "Photo/Shoot (optional)", "Making Gainz", "Blood Sweat and Gear", "Watch It", "Call Nate", "Cash Injections", "Amateur Hour", "Dirty Work", "Nate Will Be in Touch", "Too Much Baggage", "Adventures in Babysitting", "Rafa", "Fresh Evidence", "Power Play", "Child's Play (optional, missable)", "Headliners", "Close Surveillance", "Delivery Method", "Team Building", "Fully Catered", "Heist Plans in Place", "VCIA Takedown", "Tie Up Loose Ends (optional)", "Call Valentina Back", "Sunset", "Starting From Zero"]),
 ("5", "Top of the World, Ma", ["Bird in the Hand", "Taking Liberties", "VC Baby", "Doggie Bag", "Operation Savage Glory", "Honest Abe", "Unfinished Business", "Pay Abe's Fee", "Protective Custody", "The End of the Road"])]
_caps = "\n".join(f"<details><summary>Chapter {n}: {nm.replace('&', '&amp;')} ({len(ms)} missions)</summary><ol>" + "".join(f"<li>{x.replace('&', '&amp;')}</li>" for x in ms) + "</ol></details>" for n, nm, ms in _CAPS)
_c = _A["questions/chapter-1-missions.html"]
_c.update(title="GTA 6 Missions List by Chapter (Spoiler-Light) and Missables",
          h1="What are the missions in GTA 6? Full list by chapter and missables",
          desc="Every GTA 6 mission by chapter, per GTABase, including the four optional missions you can miss. Chapters 2 to 5 are collapsed to avoid spoilers.",
          answer="The story has a Prologue and five chapters. GTABase numbers 122 missions including optional ones, 27 of them in Chapter 1, from “Gone Fishing” to “Discharge Time.” Four optional missions can be missed: two in Chapter 1, one in Chapter 3 and one in Chapter 4.")
_c["body"] = _c["body"] + f"""
<h2>Chapters 2 to 5</h2>
<p class="note">Contains mission titles from later chapters. Expand a chapter only if you want to see them.</p>
<p>From GTABase's list, which names each chapter and flags two more optional missions as missable: “Raul's Next Job” (Chapter 3) and “Child's Play” (Chapter 4).</p>
{_caps}"""

ARTICULOS.append(dict(es="preguntas/secretos-easter-eggs.html", en="questions/secrets-easter-eggs.html",
 title="GTA 6 Secrets and Easter Eggs Found So Far: Aliens, Bigfoot and More",
 h1="What secrets and Easter eggs are in GTA 6? Everything found so far",
 desc="GTA 6 secrets found in the first days: the alien abduction and its trophy, the Easter egg atop Vice City's tallest tower, Bigfoot, Dexter's apartment and more.",
 chip=PART,
 answer="In the first two days, players found an alien abduction with its own trophy, a literal Easter egg atop Vice City's tallest tower, Bigfoot, Dexter Morgan's apartment and nods to Red Dead Redemption, among others. Rockstar doesn't confirm secrets: all of this comes from press coverage and players.",
 body="""<p>Rockstar doesn't confirm secrets, so everything below comes from outlets that checked it or from player videos they reported on. When only one source has it, we say so.</p>
<h2>Alien abduction (with a trophy)</h2>
<p>According to GameSpot, which lays out the steps, and The Tab:</p>
<ol>
<li>Finish Chapter 1.</li>
<li>Alone and after 2 a.m. in-game, head northwest of the Starlet Motel in Kelly County (near Port Gellhorn).</li>
<li>Look for a stranded car with flashing headlights: it points to a trail into the woods, where you'll see a blue light.</li>
<li>Offer to help the woman being abducted and fetch her car. Then you get abducted.</li>
</ol>
<p>It unlocks the “The truth is out there” trophy or achievement.</p>
<h2>The follow-up: the secret base</h2>
<p>According to GameSpot, some time later the abducted character has a dream with clues to a rescue mission at South Point Airfield in Hamlet: you get into the radio tower building through the roof and use a keypad. GameSpot says the code is “usually” 2134 and is shown in the dream; other sites give a different combination, so watch the dream in your own game. There's radiation and toxic gas inside, so move fast.</p>
<h2>A literal Easter egg</h2>
<p>There's a nest at the top of the tallest tower in Vice City. GameSpot and GamingBible say the player who found it took about seven minutes to climb; up top you can grab an egg and throw it, and we won't spoil what happens next. GamingBible describes it as a communications tower, so the exact spot depends on who's telling it.</p>
<h2>Bigfoot</h2>
<p>GameSpot places him in Gullet Marsh and says he's tied to a mission, so he's hard to miss. The Tab points to the wetlands south of Hamlet.</p>
<h2>Dexter Morgan's apartment</h2>
<p>It's on Washington Island in Vice City, near the Top Fun Drones shop in Vice Beach, per GameSpot. You can't go inside. Some players think the boat docked nearby looks like the show's Slice of Life.</p>
<h2>Nods to Red Dead and Liberty City</h2>
<ul>
<li>A Western novel about a cowboy from New Austin, a Red Dead Redemption region; GameSpot spotted it in Jacob's Tavern in Millport.</li>
<li>On the table in Jason's house early in Chapter 1, a former Liberty City mobster's memoir references 2008, the year GTA IV is set.</li>
</ul>
<p>You can read excerpts from books and magazines in the game.</p>
<h2>The secret radio station</h2>
<p>The Vault Radio unlocks by scanning a poster inside The Vault nightclub in Vice City. Details in <a href="../leonida/radio-stations.html">GTA 6 radio stations</a>.</p>
<h2>Unconfirmed</h2>
<ul>
<li><strong>A lifeguard dog:</strong> a dog in sunglasses on a jet ski that rescues stranded swimmers, around Partridge Bay and Gambit Bay according to Playday. GameSpot has also reported on the dog.</li>
<li><strong>Michael's boat:</strong> some players think a boat parked by Jason's house is Michael's from GTA V, per Game Rant. Rockstar hasn't confirmed it.</li>
</ul>
<p>This is a living page: we'll add more secrets as sources confirm them.</p>""",
 sources=[("https://www.gamespot.com/articles/gta-6-has-aliens-and-heres-how-to-find-them/", "GameSpot: GTA 6 has aliens, and here's how to find them (Nov 20, 2026)"),
          ("https://www.gamespot.com/articles/gta-6-easter-eggs-list-and-locations/", "GameSpot: GTA 6 Easter eggs and where to find them (Nov 18, 2026)"),
          ("https://www.gamingbible.com/news/gta-6-secret-cutscene-seven-minute-tower-easter-egg-795530-20261119", "GamingBible: secret cutscene behind a seven-minute climb (Nov 19, 2026)"),
          ("https://thetab.com/2026/11/20/bigfoot-and-ufos-all-the-weird-and-wonderful-things-people-are-stumbling-upon-in-gta-6", "The Tab: Bigfoot, UFOs and other weird finds in GTA 6 (Nov 20, 2026)"),
          ("https://gamerant.com/grand-theft-auto-6-gta-5-easter-egg-michael-boat/", "Game Rant: players think they found Michael's boat"),
          ("https://playday.one/2026/11/19/gta-6-cool-dog-easter-egg/", "Playday: the jet ski dog Easter egg (Nov 19, 2026)")],
 related=["questions/cheats.html", "leonida/map-leonida.html", "leonida/radio-stations.html"]))

# ---------------------------------------------------------------- SEO 20/11/2026: búsquedas reales (Trends y autocompletado)
_A = {a["en"]: a for a in ARTICULOS}
_CREDITS = ("https://www.rockstargames.com/VI/credits", "Rockstar Games: official GTA VI credits")
_CAST = [("Jason Duval", "Dylan Rourke"), ("Lucia Caminos", "Manni L. Perez"), ("Cal Hampton", "Bobby Moynihan"),
         ("Brian Heder", "Stephen Root"), ("Lori Heder", "Orlagh Cassidy"), ("Donnie", "Brad Carter"), ("Mandy", "Lexie Shoaibi"),
         ("Boobie Ike", "Mike Forbs"), ("Dre'Quan", "Naiqui Macabroad"), ("Raul Bautista", "Manny Perez"),
         ("Mia Caminos", "Roselyn Sanchez"), ("Bret Vogel", "Jariko Denman"), ("Moses “Mo” Watkins", "Aaron Morton"),
         ("Randy Kozlov", "Serge Didenko"), ("Pilot Pete", "Carl Palmer"), ("Vicki", "Taryn Manning"),
         ("Kordell Grant", "Michael Jai White"), ("DWNPLY", "Denzel Curry"), ("Arnold", "Caesar Samayoa"),
         ("Shirley Baker", "Carolee Carmello"), ("The Hitman", "Michael Hollick")]
_cast_rows = "".join(f"<tr><td>{p}</td><td>{a}</td></tr>" for p, a in _CAST)

ARTICULOS.append(dict(es="lugares/personajes-actores.html", en="leonida/voice-actors-cast.html",
 title="GTA 6 Voice Actors and Cast: Who Plays Jason, Lucia and Mandy",
 h1="Who voices Jason and Lucia? GTA 6 voice actors and cast",
 desc="GTA 6's cast from the official credits: Dylan Rourke plays Jason, Manni L. Perez plays Lucia and Lexie Shoaibi plays Mandy. Plus: is Niko Bellic in GTA 6?",
 chip=OK,
 answer="According to Rockstar's official credits, Jason Duval is played by Dylan Rourke and Lucia Caminos by Manni L. Perez. The cast also includes Stephen Root (Brian Heder), Bobby Moynihan (Cal) and Lexie Shoaibi (Mandy). Michael Hollick, who played Niko Bellic in GTA IV, is credited as “The Hitman.”",
 body=f"""<p>Rockstar published GTA 6's full credits on its official site at launch. The same performers handled voice and motion capture, according to Screen Rant.</p>
<h2>Jason and Lucia</h2>
<ul>
<li><strong>Jason Duval: Dylan Rourke.</strong> Screen Rant says it's his video game debut; he's had TV guest spots on <em>Station 19</em>, <em>Modern Family</em> and <em>9-1-1: Lone Star</em>.</li>
<li><strong>Lucia Caminos: Manni L. Perez.</strong> Not her first GTA: per Screen Rant, she appeared as a clubgoer in GTA V and GTA Online, and has guest-starred on <em>The Blacklist</em>, <em>Jessica Jones</em> and <em>Chicago P.D.</em></li>
</ul>
<p>Who they are in the story: <a href="characters.html">Jason and Lucia, the protagonists</a>.</p>
<h2>Main cast</h2>
<p>A selection from the official credits, covering characters mentioned on this site:</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="Table (scroll for more)"><table><thead><tr><th>Character</th><th>Actor</th></tr></thead><tbody>{_cast_rows}</tbody></table></div>
<p>The credits also include music cameos such as Kodak Black, who plays himself.</p>
<h2>Is Niko Bellic in GTA 6?</h2>
<p>Not confirmed. What we do know: the official credits list <strong>Michael Hollick</strong>, the actor who played Niko Bellic in GTA IV, in the role of “The Hitman.” Rockstar doesn't say that character is Niko, so we don't assume it. GameSpot also found an in-game memoir by a former Liberty City mobster that references 2008, the year GTA IV is set.</p>
<h2>What about Mandy?</h2>
<p>She's played by Lexie Shoaibi. Who she is and whether you can date her: <a href="../questions/mandy.html">Mandy in GTA 6</a>.</p>""",
 sources=[_CREDITS, ("https://screenrant.com/gta-6-cast-voice-actors/", "Screen Rant: GTA 6 full cast and voice list (Nov 19, 2026)"),
          ("https://www.gamespot.com/articles/gta-6-easter-eggs-list-and-locations/", "GameSpot: GTA 6 Easter eggs (Nov 18, 2026)")],
 related=["leonida/characters.html", "questions/mandy.html", "questions/endings-choices.html"]))

ARTICULOS.append(dict(es="preguntas/mandy.html", en="questions/mandy.html",
 title="Who Is Mandy in GTA 6? Can You Romance Her?",
 h1="Who is Mandy in GTA 6, and can you romance her?",
 desc="Mandy is Brian's tenant in Key Lento whom Jason meets in the Pipework mission. You can't romance her. Who plays her and what's known about her.",
 chip=OK,
 answer="Mandy is one of Brian Heder's tenants in Key Lento: Jason meets her in “Pipework,” a Chapter 1 mission where he collects her rent. She flirts with Jason, but you can't romance her. She's played by Lexie Shoaibi.",
 body="""<h2>Who she is</h2>
<p>She's one of Brian Heder's tenants in Key Lento, in the Leonida Keys. Jason meets her in “Pipework,” a Chapter 1 mission where Brian sends him to collect overdue rent and he ends up fixing her pipes, according to GTABase and GameSpot. The official credits list Lexie Shoaibi as Mandy.</p>
<h2>Can you romance Mandy?</h2>
<p>No. According to GameSpot, Mandy flirts with Jason throughout the mission, but the dialogue never lets you steer things toward romance, and at the end Jason leaves without the player getting a choice. You can drop by her house later and pick things back up, but that doesn't make her a romance option.</p>
<p>The game's only relationship is Jason and Lucia's, and Rockstar has said it's optional: if you want it to work, you have to nurture it. More in <a href="endings-choices.html">endings and choices</a>.</p>
<h2>Is Mandy a serial killer?</h2>
<p>That's a player theory based on items in her home and car. It isn't confirmed. GameSpot mentions Jason pulls a “curious item” out of her pipes, but nothing more.</p>""",
 sources=[("https://www.gamespot.com/articles/can-you-romance-mandy-in-gta-6/", "GameSpot: Can you romance Mandy in GTA 6? (Nov 18, 2026)"),
          ("https://www.gtabase.com/gta-6/missions/", "GTABase: GTA 6 missions list (Pipework)"), _CREDITS,
          ("https://www.techradar.com/gaming/rockstar-says-if-you-want-gta-6s-romance-between-jason-and-lucia-to-flourish-you-have-to-nurture-it-but-its-completely-optional-its-not-something-that-we-want-to-foist-upon-players", "TechRadar: Rockstar says Jason and Lucia's romance is optional"),
          ("https://beebom.com/gta-6-mandy-serial-killer/", "Beebom: the Mandy serial killer theory")],
 related=["leonida/voice-actors-cast.html", "questions/fix-jasons-house.html", "questions/endings-choices.html"]))

ARTICULOS.append(dict(es="preguntas/arreglos-casa-jason.html", en="questions/fix-jasons-house.html",
 title="How to Fix the Railing in GTA 6: All 4 Jason's House Projects",
 h1="How to fix the railing and Jason's house in GTA 6",
 desc="All four Jason's house projects in GTA 6 (steps, roof, railing and wall), where to find them, and why you must finish them before picking up Lucia.",
 chip=OK,
 answer="There are four projects at Jason's Key Lento house: the steps, the roof, the railing and the bedroom wall. Do them before you pick up Lucia, because you can't finish them afterward. The railing is behind the house, by the outdoor gym.",
 body="""<p>Early in the story, Jason lives in a waterfront house in Key Lento that Brian Heder lends him. It's a fixer-upper, and you have limited time to fix it up before Lucia gets out and moves in, according to GameSpot. Finishing the projects makes Lucia happier and strengthens their relationship.</p>
<h2>The four projects</h2>
<ol>
<li><strong>Steps:</strong> next to the stairs closest to the mailbox and driveway are some 2x4s; interact with them (Triangle / Y).</li>
<li><strong>Leaky roof:</strong> climb the yellow ladder on the front porch and interact with the shingles.</li>
<li><strong>Railing:</strong> the hardest to find. Go out the back door and down to the outdoor gym; facing the house, you'll see a gap in the railing next to a ladder. Interact with the gap.</li>
<li><strong>Wall:</strong> in the bedroom, the wall opposite the bed is half-built. Interact with the wood frame: Jason hangs drywall and paints it, and you pick the color.</li>
</ol>
<p class="note">Important: once you decide to go pick up Lucia, you can't come back to these projects.</p>
<h2>Other tasks before Lucia arrives</h2>
<p>GTABase and GameSpot list more optional Chapter 1 tasks: picking up groceries, buying flowers, buying Lucia a necklace, collecting her clothes from her friend Andy and getting a haircut. Push Square adds that Lucia reacts differently depending on whether the house was ready in time.</p>
<p>To be safe, save to another slot first: <a href="how-to-save.html">how to save</a>. Full list in <a href="chapter-1-missions.html">GTA 6 missions</a>.</p>""",
 sources=[("https://www.gamespot.com/articles/how-to-fix-all-projects-at-jasons-house-in-gta-6/", "GameSpot: How to fix all projects at Jason's house in GTA 6 (Nov 18, 2026)"),
          ("https://www.gtabase.com/gta-6/missions/", "GTABase: Chapter 1 missions (Feng Shui and optional tasks)"),
          (PSQ, "Push Square: Grand Theft Auto 6 review")],
 related=["questions/chapter-1-missions.html", "questions/mandy.html", "questions/endings-choices.html"]))

ARTICULOS.append(dict(es="dinero/codigos-cajas-fuertes.html", en="money/safe-codes.html",
 title="GTA 6 Safe Codes: Which Are Fixed and Which Are Random",
 h1="GTA 6 safe codes: which are fixed and which are random",
 desc="GTA 6 safe codes in stores are randomized, but some locations (Brooks Boatworks, Kingpin Bowling) have fixed ones. The list and how to find the rest.",
 chip=("warn", "Unconfirmed"),
 answer="GTA 6 safe codes in stores, jewelers and banks are randomized and change every robbery, so no list works. Some specific locations do have fixed codes, such as Brooks Boatworks (6823) or Kingpin Bowling (0300), according to Vandal (Dec 18, 2026; not confirmed by another source).",
 body="""<h2>Random or fixed: the rule</h2>
<ul>
<li><strong>Random:</strong> safes in stores, jewelers, pawn shops and banks. According to GameSpot and PlayNews, the code changes every playthrough and even if you rob the same store twice.</li>
<li><strong>Fixed:</strong> according to Vandal (guide dated Dec 18, 2026 and still marked "under construction"), safes and keypads at illegal operations and some specific locations always use the same code.</li>
<li><strong>No code:</strong> small safes can be forced without explosives and usually hold little cash.</li>
</ul>
<h2>Fixed codes listed by Vandal</h2>
<p>These come from a single source: try them, and if they don't work in your game use the methods below. We left out story-related codes to avoid spoilers.</p>
<table><thead><tr><th>Location</th><th>Code</th></tr></thead><tbody>
<tr><td>Sunrise trailer park</td><td>6769</td></tr>
<tr><td>Kingpin Bowling</td><td>0300</td></tr>
<tr><td>La Cáscara motel</td><td>6969</td></tr>
<tr><td>Brooks Boatworks</td><td>6823</td></tr>
<tr><td>Farm Fix meth lab</td><td>2121</td></tr>
<tr><td>Chatfield Storage & Logistics</td><td>5800</td></tr>
<tr><td>Leonida Carrier warehouse</td><td>9256</td></tr>
<tr><td>Carter Mining boat shed</td><td>9525</td></tr>
<tr><td>Nova Auto scrapyard</td><td>7777</td></tr>
<tr><td>Palmer Fishing warehouse</td><td>1886</td></tr>
<tr><td>Ambrosia junkies' safe</td><td>4242</td></tr>
<tr><td>Janjak Workshop safe</td><td>4444</td></tr>
<tr><td>Saber Shipping depot</td><td>8046</td></tr>
<tr><td>Saber Shipping facilities</td><td>1122</td></tr>
</tbody></table>
<h2>How to find a random code</h2>
<ul>
<li>Search neutralized guards and look for sticky notes near the safe or in the office, or office computer screens in back rooms (PlayNews).</li>
<li>Threaten an employee: according to Vandal, the game offers an option to ask for the code during the robbery.</li>
<li>According to GameSpot, Focus mode (click both sticks) helps spot what you can interact with. Once you have the code, Vandal says the game remembers it and shows it in the bottom-right corner.</li>
</ul>
<h2>If you can't find it</h2>
<ul>
<li>Small safes can be picked; lockboxes open with the Snap Gun, which arrives as you progress through the story (PlayNews).</li>
<li>Almost any safe can be blown open with explosives, but it's loud and usually trips the alarm.</li>
<li>At banks, neutralize cameras and guards first. The vault only opens briefly when an armored-truck driver gets out (PlayNews).</li>
</ul>
<h2>Before you open the safe</h2>
<p>Handle the crowd, disable the alarm and destroy the camera footage first. Every step is in <a href="make-money.html">how to rob a store without tripping the alarm</a>. To keep what you take, see <a href="buckme-bank.html">how the bank and savings work</a>.</p>
<p>Safe codes aren't cheats: <a href="../questions/cheats.html">GTA 6 cheats</a> are entered on the phone and only work after the story.</p>""",
 sources=[("https://www.gamespot.com/articles/gta-6-safe-codes-and-robberies-guide/", "GameSpot: GTA 6 safe codes and robberies guide (Nov 18, 2026)"),
          ("https://vandal.elespanol.com/guias/guia-grand-theft-auto-vi-trucos-consejos-y-secretos/cajas-fuertes-y-codigos", "Vandal: GTA 6 safe codes and keypads (Dec 18, 2026, in Spanish)"),
          ("https://www.playnews.gg/es/guias/codigos-de-cajas-fuertes-en-gta-6-donde-encontrarlos-y-que-hacer-sin-ellos", "PlayNews: GTA 6 safe codes (Nov 18, 2026, in Spanish)")],
 related=["money/make-money.html", "questions/cheats.html", "money/buckme-bank.html"]))

# Títulos alineados con lo que se busca
_A["questions/how-to-save.html"].update(title="Does GTA 6 Autosave? How to Save Your Game (15 Slots)",
    h1="Does GTA 6 autosave? How to save your game",
    desc="Yes, GTA 6 autosaves, and it has 15 manual save slots. How to save, when you can't, and why cheats block saving.")
_A["pc-online/gta-6-pc.html"].update(title="Is GTA 6 on PC or Steam? Release Date and What Take-Two Says",
    h1="Is GTA 6 on PC? When it's coming to PC and Steam",
    desc="GTA 6 isn't on PC or Steam and has no PC date. What Take-Two has said, and how long GTA V and Red Dead Redemption 2 took to reach PC.")
_A["leonida/map-leonida.html"].update(title="GTA 6 Map: Leonida's Regions, Counties and Vice City")
_A["questions/chapter-1-missions.html"].update(title="GTA 6 Missions List: How Many Chapters and Every Mission")
_A["pc-online/price-editions.html"].update(title="How Much Is GTA 6? Standard $79.99 vs Ultimate $99.99")

_ps = _A["issues/ps5-pro-vs-ps5-vs-xbox.html"]
_ps["body"] = _ps["body"].replace("<h2>Is a PS5 Pro worth it just for this?</h2>", """<h2>Why does GTA 6 look blurry?</h2>
<p>Internal resolution. Per Digital Foundry's analysis, the game renders internally at 1440p on PS5 and upscales, while Series S starts from 720p to reach 1080p, so it can look softer than on PS5 Pro, which upscales with PSSR. No in-game setting changes that, since every console runs at 30fps.</p>
<h2>Is a PS5 Pro worth it just for this?</h2>""", 1)
_x = _A["issues/ps4-xbox-one.html"]
_x["body"] = _x["body"] + """
<h2>What about Nintendo Switch 2, Steam or Game Pass?</h2>
<p>Rockstar has only released GTA 6 on PS5 and Xbox Series X|S. There's no Nintendo Switch 2 or PC version, so it isn't on Steam either (more in <a href="../pc-online/gta-6-pc.html">GTA 6 on PC</a>). Rockstar hasn't announced GTA 6 for Game Pass.</p>"""
_c = _A["leonida/characters.html"]
_c["body"] = _c["body"].replace("<h2>Other official characters</h2>", """<h2>Who voices them</h2>
<p>According to the official credits, Jason is played by Dylan Rourke and Lucia by Manni L. Perez. The full cast is in <a href="voice-actors-cast.html">GTA 6 voice actors and cast</a>.</p>
<h2>Other official characters</h2>""", 1)
_c["sources"] = _c["sources"] + [_CREDITS]

# Navidad y Reyes (5/12/2026): guía para padres y guía de regalos. Español en paginas_reyes.py.
_REYES = dict(pub="2026-12-05T12:00:00+01:00", reviewed=("2026-12-05", "Reviewed December 5, 2026"),
              review=("2026-12-05", "Reviewed December 5, 2026", "December 5, 2026"))
ARTICULOS.append(dict(es="preguntas/gta-6-para-padres.html", en="questions/gta-6-for-parents.html",
 title="Is GTA 6 OK for Kids? Age Rating and Parental Controls",
 h1="Is GTA 6 OK for kids? Age rating and parental controls",
 desc="GTA 6 is rated M (17+) by the ESRB and PEGI 18 in Europe. What's in it, and how to limit age, play time, spending and chat on PS5 and Xbox.",
 chip=OK,
 answer="No. GTA 6 is rated M for Mature 17+ by the ESRB and PEGI 18 (adults only) in Europe, for graphic violence, sexual content and drug use. If a younger player is going to play it anyway, PS5 and Xbox let you limit game ratings, play time, spending and chat.",
 body="""<h2>What the ratings say</h2>
<ul>
<li><strong>ESRB (US and Canada): M for Mature 17+</strong>, with seven content descriptors: Blood and Gore, Intense Violence, Mature Humor, Nudity, Strong Language, Strong Sexual Content, and Use of Drugs and Alcohol. It also flags In-Game Purchases.</li>
<li><strong>PEGI (Europe): 18.</strong> PEGI says it restricts the game to adults because of "strong graphic violence, strong sexual themes and use of illegal drugs."</li>
</ul>
<h2>What's in the game</h2>
<p>A summary of what the ESRB and PEGI listings describe:</p>
<ul>
<li><strong>Violence:</strong> you play as two criminals, Jason and Lucia, and missions involve stealing cars, heists and dealing drugs. You can attack anyone, including civilians and police; violence is bloody and realistic, with decapitation and dismemberment, and there are scenes with torture victims.</li>
<li><strong>Sex and nudity:</strong> sex scenes, nudity, and private dances in clubs where the player can touch the dancers.</li>
<li><strong>Drugs and alcohol:</strong> the player character can use cocaine, marijuana and other drugs at any time, and cutscenes show drug use.</li>
<li><strong>Language:</strong> frequent strong profanity; the ESRB also notes a racial slur, and PEGI mentions discriminatory language on the in-game TV and radio.</li>
</ul>
<h2>Online and purchases</h2>
<p>GTA 6 is single-player: there's no online mode for now (see <a href="../pc-online/gta-6-online.html">does GTA 6 have online?</a>). Both ratings flag in-game purchases; PEGI notes the game can be played without them. There's also <a href="../pc-online/gta-plus.html">GTA+</a>, a paid monthly membership. A spending limit on the console avoids surprises.</p>
<h2>Parental controls on PS5</h2>
<ol>
<li>Set up a family on the console under <em>Settings &gt; Family and Parental Controls &gt; Family Management</em>. You can also do it from your PlayStation account on the web or with the PlayStation Family app.</li>
<li>Pick the child and set the age level for games and apps: they can only start games rated at or below that age.</li>
<li>Use the play time settings to limit how long they play each day.</li>
<li>The monthly spending limit is set to 0 by default, according to Sony; purchases come out of the family manager's wallet.</li>
<li>Under <em>Communication and User-Generated Content</em>, choosing <em>Restrict</em> turns off text messages and voice chat with other players.</li>
</ol>
<h2>Parental controls on Xbox Series X|S</h2>
<ol>
<li>Create a family group with your Microsoft account and install the Xbox Family Settings app (iOS and Android).</li>
<li>Filter games and apps by age rating.</li>
<li>Set daily screen time limits, overall or for a single game.</li>
<li>Turn on <em>Ask to buy</em> to get an email when your child wants to buy something.</li>
<li>Allow or block online multiplayer and chat.</li>
</ol>
<h2>Buying it as a gift?</h2>
<p>First check the console is a PS5 or an Xbox Series: <a href="../issues/ps4-xbox-one.html">it doesn't run on PS4</a>. Editions, prices and other gift ideas are in our <a href="gta-6-gift-guide.html">GTA 6 gift guide</a>.</p>""",
 sources=[("https://www.esrb.org/ratings/41627/grand-theft-auto-vi/", "ESRB: Grand Theft Auto VI rating (M, Mature 17+)"),
          ("https://pegi.info/search-pegi?q=grand+theft+auto+VI", "PEGI: Grand Theft Auto VI (PEGI 18)"),
          ("https://www.playstation.com/en-us/support/account/ps5-parental-controls-spending-limits/", "PlayStation: PS5 parental controls and spending limits"),
          ("https://www.xbox.com/en-US/family-hub", "Xbox: Family Hub"),
          ("https://www.xbox.com/es-ES/apps/family-settings-app", "Xbox: Xbox Family Settings app")],
 related=["questions/gta-6-gift-guide.html", "pc-online/price-editions.html", "pc-online/gta-plus.html"], **_REYES))

ARTICULOS.append(dict(es="preguntas/regalos-gta-6.html", en="questions/gta-6-gift-guide.html",
 title="GTA 6 Gift Guide: What to Buy and What to Check First",
 h1="What to get a GTA 6 fan: a holiday gift guide",
 desc="Before you gift GTA 6, check the console, the region and free space. Editions and prices, the disc-less box, and ideas if they already own it.",
 chip=OK,
 answer="If they don't have it yet, gift the game: the Standard Edition is $79.99 (boxed or digital) and the Ultimate Edition is $99.99 (digital only). First check three things: they have a PS5 or Xbox Series, a PlayStation box matches their account's region, and they have up to 212 GB free. If they already own it, see the ideas below.",
 body="""<h2>Three things to check before you buy</h2>
<ol>
<li><strong>The console.</strong> GTA 6 is only out on PS5 and Xbox Series X|S. It doesn't run on PS4, and on Xbox One it's cloud-only (<a href="../issues/ps4-xbox-one.html">GTA 6 on PS4 and Xbox One</a>).</li>
<li><strong>The region.</strong> The boxed edition has no disc, just a download code. Rockstar says PlayStation codes are locked to the account's region; Xbox codes aren't. If the person's account is from another country, check first (<a href="../issues/physical-edition-no-disc.html">the physical edition has no disc</a>).</li>
<li><strong>Free space.</strong> Rockstar asks for up to 212 GB free depending on the console (<a href="../issues/download-size.html">GTA 6 download size</a>).</li>
</ol>
<h2>If they don't have the game yet</h2>
<ul>
<li><strong>Standard Edition, $79.99:</strong> boxed (with a code) or digital. The box is the one you can wrap.</li>
<li><strong>Ultimate Edition, $99.99:</strong> digital only, with extra vehicles, weapons, businesses and more (<a href="../pc-online/price-editions.html">what Ultimate adds</a>).</li>
</ul>
<p>These are the US launch prices announced by Take-Two. Prices change with sales, so check on the day you buy.</p>
<h2>If they already own it</h2>
<ul>
<li><strong>The Ultimate Edition Upgrade:</strong> Standard owners can buy it separately.</li>
<li><strong>Store credit for their console</strong> (a PlayStation Store or Xbox gift card), for example to pay for <a href="../pc-online/gta-plus.html">GTA+</a>. Buy a card for the store of the country their account is in.</li>
<li><strong>More PS5 storage:</strong> according to Sony, the PS5 supports a compatible M.2 SSD of up to 8 TB, and games play straight from it. Check Sony's requirements first: not every M.2 SSD works. A USB external drive can store PS5 games, but they have to be moved back to the internal SSD to play.</li>
</ul>
<h2>No console, or only a PS4?</h2>
<p>They'll need a PS5 or an Xbox Series. The differences between models are in <a href="../issues/ps5-pro-vs-ps5-vs-xbox.html">GTA 6 on PS5 Pro vs PS5 vs Xbox Series</a>.</p>
<h2>Watch out for</h2>
<ul>
<li><strong>PC versions:</strong> GTA 6 isn't out on PC. Any site selling or giving away a PC download is fake (<a href="../pc-online/gta-6-pc.html">GTA 6 on PC</a>).</li>
<li><strong>Gifting it to a minor:</strong> it's rated M (17+) and PEGI 18. What's in it and how to set limits on the console: <a href="gta-6-for-parents.html">is GTA 6 OK for kids?</a></li>
</ul>""",
 sources=[(RS_ED, "Rockstar Support: GTA VI platforms, editions and versions"),
          (RS_INST, "Rockstar Support: GTA VI installation requirements"),
          ("https://ir.take2games.com/node/32311", "Take-Two: Grand Theft Auto VI pre-orders announcement (June 24, 2026)"),
          ("https://www.playstation.com/en-us/accessories/storage-solutions/", "PlayStation: extra storage for PS5 (M.2 SSD and USB)")],
 related=["questions/gta-6-for-parents.html", "issues/physical-edition-no-disc.html", "issues/ps5-pro-vs-ps5-vs-xbox.html"], **_REYES))

# ---------------------------------------------------------------- actualización semanal 16/12/2026
ARTICULOS.append(dict(es="novedades/ventas-gta-6.html", en="pc-online/gta-6-sales.html",
 pub="2026-12-16T12:00:00+01:00", reviewed=DEC16, review=("2026-12-16", "Reviewed December 16, 2026", "December 16, 2026"),
 title="How Many Copies Has GTA 6 Sold? Official Sales and Estimates",
 h1="How many copies has GTA 6 sold?",
 desc="GTA 6 sold 32.5 million copies before launch and $3.79 billion on day one, according to Take-Two. What's official and what later estimates say.",
 chip=PART,
 answer="Take-Two hasn't given a total yet. Officially, GTA 6 sold 32.5 million copies before launch and made $3.79 billion in retail sales on day one (November 19, 2026), a record for entertainment. Analyst firm GameDiscoverCo estimates about 58.5 million copies through November 30, but that isn't an official figure.",
 body="""<h2>What's official (Take-Two, November 20, 2026)</h2>
<ul>
<li><strong>32.5 million copies</strong> sold before launch, across all platforms.</li>
<li><strong>$3.79 billion</strong> in day-one retail sales worldwide, based on company estimates through the end of November 19. Take-Two calls it a record for entertainment in any medium.</li>
<li>The Grand Theft Auto series has sold nearly 480 million units, and GTA V nearly 235 million.</li>
</ul>
<p>Take-Two hasn't broken the figures down by console or between boxed and digital copies.</p>
<h2>What's estimated</h2>
<p><span class="chip warn">Unconfirmed</span> According to TweakTown (December 8, 2026), analyst firm GameDiscoverCo estimates about <strong>58.5 million copies</strong> and roughly $5 billion through November 30, with about 77% of sales on PS5. That's an outside estimate, not a Take-Two figure, and the article's platform splits don't fully add up.</p>
<h2>When will there be a new official figure?</h2>
<p>Take-Two usually updates sales in its next quarterly earnings report. We'll add it here when it's out.</p>
<h2>Related</h2>
<p>Don't have it yet? See <a href="price-editions.html">how much GTA 6 costs</a>. Wondering about a computer version? See <a href="gta-6-pc.html">when GTA 6 is coming to PC</a>.</p>
<h2>Change log</h2>
<p>Dec 16, 2026: page created with Take-Two's official November 20 figures and GameDiscoverCo's estimate.</p>""",
 sources=[("https://www.take2games.com/ir/news/grand-theft-auto-vi-shatters-entertainment-box-office-records", "Take-Two: Grand Theft Auto VI shatters entertainment box office records with $3.79 billion in day one retail sales (Nov 20, 2026)"),
          ("https://www.tweaktown.com/news/115150/gta-6-is-approaching-60-million-sales-and-5-billion-in-revenue-with-ps5-driving-77-of-sales/index.html", "TweakTown: GameDiscoverCo estimate, nearly 60 million sales (Dec 8, 2026)")],
 related=["pc-online/price-editions.html", "pc-online/gta-6-online.html", "pc-online/patch-notes-updates.html"]))

# Páginas que no son artículos: equivalencias para hreflang y el selector.
OTRAS = {
    "index.html": "en/",
    "guia-inicio.html": "en/beginners-guide.html",
    "sobre.html": "en/about.html",
    "aviso-legal.html": "en/legal-notice.html",
    "privacidad.html": "en/privacy.html",
    "cookies.html": "en/cookies.html",
    "buscar.html": "en/search.html",
    "404.html": "en/404.html",
}

MAPA = {a["es"]: "en/" + a["en"] for a in ARTICULOS}
MAPA.update({f'{v["es"]}/index.html': f"en/{k}/" for k, v in SECCIONES_EN.items()})
MAPA.update(OTRAS)
