import csv
import random
from pathlib import Path

random.seed(42)

DISCUSSION = [
    (
        "Elden Ring's open world works because FromSoft gates difficulty geographically instead of through level numbers — you can stumble into Caelid at hour 5 and the game tells you 'not yet' through sheer damage, which is smarter than Skyrim's invisible level scaling.",
        "",
    ),
    (
        "I've put 40 hours into Palworld and the survival loop actively fights the creature-collecting loop: hunger and base upkeep interrupt exploration every 10 minutes, which makes the game feel like two designs bolted together rather than one cohesive vision.",
        "",
    ),
    (
        "Is Baldur's Gate 3 worth it if I bounced off Divinity Original Sin because of the tactical grid? I liked the story in DOS2 but the combat pacing dragged — BG3 looks faster but I don't want another 80-hour inventory management sim.",
        "",
    ),
    (
        "The reason Helldivers 2 works as a co-op shooter is that friendly fire and limited respawns force communication. Most live-service shooters remove friction entirely; Arrowhead kept the friction that creates stories.",
        "",
    ),
    (
        "Capcom's RE Engine keeps proving itself: RE4 Remake, Village, and DMC5 all share tech but feel distinct because art direction and camera distance change more than raw polygon counts. It's a pipeline win, not just a graphics flex.",
        "",
    ),
    (
        "Hades 2's early access launch is unusually polished because Supergiant treats EA as a vertical slice, not a prototype. The boon synergies already have clearer telegraphing than Hades 1 had at 1.0.",
        "",
    ),
    (
        "Starfield's ship combat is essentially Freelancer with slower time-to-kill. That's fine for RPG pacing but it means dogfights lack the readable feedback loop that makes space combat in Elite Dangerous satisfying.",
        "",
    ),
    (
        "If you only play 5 hours a week, I'd skip live-service dailies entirely and pick something with self-contained arcs — Metroid Dread, Portal 2, or even a Yakuza chapter run fits that schedule better than Destiny.",
        "",
    ),
    (
        "The PS5 Pro pricing debate misses the point: it's a mid-cycle revision for people who already own 4K TVs and care about 60fps modes. For everyone else, a Series S or base PS5 still runs the same games.",
        "",
    ),
    (
        "Monster Hunter Wilds changing the guard system to a focus mode makes greatsword feel less committed per swing, which helps newcomers but removes some of the positional risk that made World/Iceborne high-skill.",
        "",
    ),
    (
        "Indie roguelikes oversaturate the 'meta-progression unlock' template. Games like Balatro succeed because the loop is transparent math you can optimize, not opaque +5% stat bumps spread across 40 runs.",
        "",
    ),
    (
        "Ubisoft's open-world formula fatigue is really a pacing problem: map icons reward checklist completion before the core mechanic is mastered. Assassin's Creed Mirage works because it shrinks the map and front-loads stealth tools.",
        "",
    ),
    (
        "Xbox Game Pass hurts day-one sales but increases trial conversion for mid-tier games that would otherwise disappear after week one. It's closer to a marketing channel than pure subscription revenue.",
        "",
    ),
    (
        "FromSoftware bosses work because attack animations are long enough to read but not so long that failure feels arbitrary. Nightreign's co-op bosses seem tuned for two players breaking poise simultaneously — solo feels like an afterthought.",
        "",
    ),
    (
        "The Steam Deck succeeded because Valve optimized for a single GPU tier and Proton as a compatibility layer, not because handheld PC was a new idea. GPD Win existed for years but needed per-game tinkering.",
        "",
    ),
    (
        "Final Fantasy VII Rebirth's open zones borrow from Xenoblade's segment structure more than FF15's empty fields. Side content feeds back into party relationships, which keeps optional content from feeling like MMO fetch quests.",
        "",
    ),
    (
        "Nintendo's online infrastructure is weak, but local multiplayer design on Switch — Snipperclips, Mario Kart, Smash — still solves the 'couch co-op in 2024' problem better than most cross-play APIs.",
        "",
    ),
    (
        "Larian's turn-based BG3 mod support will matter more than ray tracing for longevity. The DOS2 mod scene kept that game relevant for five years; BG3's toolkit scope suggests the same trajectory.",
        "",
    ),
    (
        "Tekken 8's heat system compresses match length by giving comeback tools without full comeback mechanics like X-Factor. It's readable in spectating, which matters for FGC growth on Twitch.",
        "",
    ),
    (
        "The GTA VI trailer pacing suggests Rockstar is selling vignettes, not a linear plot beat sheet. That fits the series' switch-protagonist structure but makes pre-release speculation less useful than with RDR2.",
        "",
    ),
    (
        "Civilization VII changing ages mid-campaign is risky: it can reset player investment unless legacy choices carry meaningful weight. Humankind tried similar era shifts and players bounced when builds felt invalidated.",
        "",
    ),
    (
        "Satisfactory's factory sim works because conveyor throughput is visually inspectable — you see bottlenecks. Dyson Sphere Program hides more behind menus, which appeals to spreadsheet players but hurts onboarding.",
        "",
    ),
    (
        "Sony closing Concord after two weeks isn't just a flop story; it shows how hero-shooter matchmaking needs either a massive casual funnel or a ranked scene on day one. Neither existed here.",
        "",
    ),
    (
        "Hollow Knight: Silksong taking this long suggests Team Cherry is polishing vertical level design, not expanding scope. The original's best moments were tight rooms with ability gating — more of that doesn't need a bigger map.",
        "",
    ),
    (
        "Diablo IV season design improved once they stopped stacking too many systems per season. Season 5's loot filters address inventory friction, which was a bigger retention killer than missing endgame raids.",
        "",
    ),
    (
        "Astro Bot's level design teaches mechanics in 30-second micro-stages before combining them. It's Mario 3D World pacing on rails — short, readable, no 20-minute tutorial cave.",
        "",
    ),
    (
        "EA Sports FC's Ultimate Team economy is designed around scarcity events, not fair competition. If you care about ranked play without spending, seasons mode or offline leagues are the actual product.",
        "",
    ),
    (
        "The Witcher 3 next-gen update didn't change quest design, but draw distance and load times make Novigrad feel less claustrophobic. Technical refreshes can change perception of world scale without new content.",
        "",
    ),
    (
        "Black Myth: Wukong's stamina-heavy combat sits between Souls and action brawler — deflect windows are generous but punish whiffing more than Sekiro. That middle ground will confuse players expecting one or the other.",
        "",
    ),
    (
        "Valve announcing a new Half-Life game would move hardware, but Alyx proved they're willing to ship when the design justifies VR. A flat-screen HL3 has to justify itself against modern narrative shooters, not nostalgia alone.",
        "",
    ),
    (
        "Persona 3 Reload keeping the old dungeon structure was the right call for purists, but modern QoL means Tartarus fatigue hits later, not never. The music and social link rewrites carry more of the pacing now.",
        "",
    ),
    (
        "Fortnite's UEFN tools lower the barrier for creative modes but centralize discovery inside Epic's algorithm. Roblox has the same tension: creators build, platform owners capture attention.",
        "",
    ),
    (
        "F-ZERO 99 as a battle royale remix works because original F-Zero already had high speed and narrow tracks — shrinking the player count per heat keeps races readable on Switch hardware.",
        "",
    ),
    (
        "Remedy's Connected Universe (Control + Alan Wake 2) succeeds when lore is environmental, not expository cutscenes. AW2's live-action inserts work when they interrupt gameplay rhythm intentionally, not randomly.",
        "",
    ),
    (
        "Minecraft's cave update changed exploration more than any mob addition because ore distribution changed routing behavior. Community servers still use pre-1.18 maps for a reason — economies were built on old mining patterns.",
        "",
    ),
    (
        "Street Fighter 6's World Tour mode is the best onboarding Capcom has shipped because it teaches motion inputs in context, not in a practice menu disconnected from damage payoff.",
        "",
    ),
    (
        "Bethesda's mod scene keeps Starfield alive on PC, but Creation Engine 2 mod tools arriving late means the first year is always rough. Skyrim followed the same curve.",
        "",
    ),
    (
        "Like a Dragon: Infinite Wealth swaps turn-based for real-time in places, but the job system still encourages setup turns. It's hybrid design, not a full genre pivot.",
        "",
    ),
    (
        "The Xbox acquisition of Activision Blizzard matters less for Call of Duty on Game Pass day one and more for older IP rehabilitation — Tony Hawk, Guitar Hero, and single-player Blizzard archives.",
        "",
    ),
    (
        "Slay the Spire 2 adding multiplayer co-op runs risks slowing the roguelike decision loop. The first game worked because turns were asynchronous in your head — simultaneous planning could muddy that.",
        "",
    ),
    (
        "Zelda: Tears of the Kingdom's ultrahand building broke puzzle design in the best way: players engineer solutions the devs didn't script. That's harder to replicate in linear AA games with fixed toolkits.",
        "",
    ),
    (
        "Resident Evil 9 returning to horror over action means camera tightness and ammo scarcity matter more than DPS. RE7 already proved first-person claustrophobia fits modern consoles.",
        "",
    ),
    (
        "Gran Turismo 7's physics-first approach still appeals to wheel players, but daily races need better matchmaking by safety rating, not just DR, to reduce dive-bombing in B-class lobbies.",
        "",
    ),
    (
        "Indiana Jones and the Great Circle leaning into exploration over set-piece shooting fits MachineGames' strengths from Wolfenstein's hub levels more than Crystal Dynamics' cinematic QTE peaks.",
        "",
    ),
    (
        "Sea of Stars homages Chrono Trigger structure — party combinations in combat, chapter breaks, no random encounters — but modern pacing means shorter dungeons with fewer backtrack segments.",
        "",
    ),
    (
        "Marvel Rivals succeeds because hero shooters need identifiable silhouettes and readable ultimates; Overwatch 2's balance patches struggled when kits overlapped too much.",
        "",
    ),
    (
        "Kingdom Come Deliverance 2 doubling down on historical simulation means combat is still clumsy by design — Henry isn't a superhero. That niche is smaller but more loyal than mainstream RPG audiences.",
        "",
    ),
    (
        "The Game Awards audience voting skews toward recently marketed titles, not long-tail indie quality. It's a hype barometer, not a curated canon — useful if you read it that way.",
        "",
    ),
    (
        "Silent Hill 2 Remake changing camera to over-shoulder alters fear: you lose fixed-camera dread but gain environmental detail in darkness. It's a trade, not a straight upgrade.",
        "",
    ),
    (
        "Clair Obscur: Expedition 33's turn-based timing parries borrow from JRPG QTE without feeling like Final Fantasy 13 button mashes — the rhythm is tied to enemy telegraphs you learn over runs.",
        "",
    ),
    (
        "Patch 2.1 fixed the crash on Series X when fast-traveling from the citadel, but the endgame faction rep grind still caps at a pace that assumes daily login streaks. Playable now, live-service bones still showing.",
        "Borderline: two specific points — labeled discussion per multi-point rule",
    ),
    (
        "Compared to Armored Core VI, Stellar Blade's parry window is wider but enemy attack tells are noisier — more particles, less silhouette read. AC6 rewards patience; Stellar Blade rewards reaction speed.",
        "",
    ),
    (
        "If you liked Disco Elysium for dialogue checks but hated walking, Pentiment is shorter and more location-dense. If you need combat, neither game is your answer.",
        "",
    ),
    (
        "The new Fable being in Forza Horizon's Playground Games studio suggests vehicle traversal and village hubs might matter as much as moral choice systems. That's a different identity than Lionhead's satire-forward writing.",
        "",
    ),
    (
        "Rain World is brutal because the slugcat moves on animation commitment — you can't cancel into a jump mid-slide. That design choice creates predator tension but will filter out 90% of cozy-platformer fans.",
        "",
    ),
    (
        "Dragon's Dogma 2's pawn system is brilliant for async co-op flavor but the repetition of 'I've seen this dialogue line 40 times' shows the LLM-ish pawn bark pool needed more variety, not more pawn types.",
        "",
    ),
    (
        "Split Fiction requiring two players isn't a gimmick — the design is synchronized set pieces where single-player would need AI companions that break timing puzzles. Co-op-only is the honest product.",
        "",
    ),
    (
        "Metaphor: ReFantazio's calendar pressure mirrors Persona's social sim but adds campaign strategy on the world map. Missing a deadline feels like missing a palace deadline, not a generic quest timer.",
        "",
    ),
    (
        "Call of Duty's annual release cadence means Warzone integration matters more than campaign length for retention. Campaign is marketing spend; DMZ and ranked are the product.",
        "",
    ),
    (
        "Sonic Frontiers' open zones were rough at launch but the combat update added combo depth that made cyberspace stages feel like reward rooms instead of chores. Post-launch support changed the game's identity.",
        "",
    ),
    (
        "Avowed being first-person Obsidian RPG means readability of enemy windups matters more than isometric cover angles. Pillars combat didn't translate 1:1 and that's okay if they tune telegraphs clearly.",
        "",
    ),
    (
        "The Nintendo Direct mini showcases often drop smaller titles that need discovery — WarioWare, rhythm games, and retro compilations. They're not headline material but they move hardware among family buyers.",
        "",
    ),
    (
        "Hollow Knight's charm is low-HP tension; Silksong adding a silk speed boost changes encounter design from dodge-read to route-planning. Different skill expression, not strictly harder.",
        "",
    ),
    (
        "Live-service games that remove content vaulting like Destiny 2 learned the hard way: players treat purchases as archival. Sunsetting strikes broke trust more than any balance patch.",
        "",
    ),
    (
        "Paper Mario: TTYD on Switch runs at a stable frame rate but the battle stage transitions are still slow — turn-based RPGs on modern hardware shouldn't pad load between each jump attack.",
        "",
    ),
    (
        "Warframe's new player experience finally front-loads movement fun before modding spreadsheets. Previous tutorials dumped mod polarity before you could bullet jump consistently.",
        "",
    ),
    (
        "Cities Skylines 2 launched with performance issues because simulation depth scaled with population faster than CPU single-thread headroom. Modders fixed camera; simulation tick rate needs engine work.",
        "",
    ),
    (
        "Metal Gear Solid Delta being a remake of MGS3 raises the question of whether Kojima's pacing survives modern cutscene tolerance. MGS3's radio calls are optional lore, not mandatory — that helps.",
        "",
    ),
    (
        "Balatro's joker synergies work because probabilities are legible — you can mental-math roughly 1-in-13 deck outcomes. Roguelikes that hide math behind opaque proc rates feel like slot machines.",
        "",
    ),
    (
        "Prince of Persia: The Lost Crown's Metroidvania map is tighter than Hollow Knight's — backtracking is minutes, not hours. That respects adult play sessions without dumbing down ability gating.",
        "",
    ),
    (
        "The Elder Scrolls Online's yearly expansions keep churn low because horizontal progression avoids power creep resets. WoW expansions invalidate gear; ESO adds systems without deleting your build.",
        "",
    ),
    (
        "Lies of P's weapon assembly system is more than cosmetic — blade and handle stats change moveset speed and stagger. It's Bloodborne trick weapons with clearer UI than FromSoft usually provides.",
        "",
    ),
    (
        "Animal Crossing: New Horizons' update cadence slowed but the terraforming tools created a creative platform. Nintendo treats it like a social canvas, not a live-service shooter roadmap.",
        "",
    ),
    (
        "Returnal's roguelike structure fit the narrative themes of repetition and trauma better than a linear third-person shooter would. Housemarque merged genre and story, not just genre and graphics.",
        "",
    ),
    (
        "S.T.A.L.K.E.R. 2's anomalies and radiation zones force route choice in ways open-world shooters usually avoid with fast travel everywhere. The friction is the atmosphere.",
        "",
    ),
    (
        "Fire Emblem Engage front-loads anime crossover fan service but the tactical grid is crisp — three-unit adjacency bonuses are easier to parse than Three Houses' battalion systems for newcomers.",
        "",
    ),
    (
        "No Man's Sky's redemption arc is a case study in fixing communication before features. Players left because promises weren't matched; they returned when patches were shipped quietly and consistently.",
        "",
    ),
    (
        "Tekken's rollback netcode adoption in 8 matters more for EU vs US matches than graphics upgrades. FGC players will tolerate ugly menus if online is stable.",
        "",
    ),
    (
        "Ghost of Tsushima's Kurosawa mode is not a gimmick filter — high contrast changes readability of enemy tells in tall grass, which subtly shifts combat decisions.",
        "",
    ),
    (
        "Outer Wilds is best experienced blind, but the loop structure — 22-minute solar system reset — means spoilers about puzzle solutions hurt more than plot twists. Community etiquette around that is unusually strict.",
        "",
    ),
    (
        "GTA Online's economy inflation means new players face grind walls unless they buy shark cards — Rockstar balances around veteran inventories, not fresh starters.",
        "",
    ),
    (
        "Doom: The Dark Ages adding melee variety addresses the complaint that Eternal's loop was too rigid, but adding too many tools could dilute the push-forward identity. Id usually trims rather than expands.",
        "",
    ),
    (
        "XCOM 2's timed missions create tension but punish exploration builds. Chimera Squad's shorter missions were an experiment in lowering session length without removing permadeath stakes.",
        "",
    ),
    (
        "The Last of Us Part II's combat encounter design uses listen mode and throwable distractions differently per difficulty — grounded mode forces lean peeking in ways normal mode skips.",
        "",
    ),
    (
        "Pikmin 4's night expeditions add risk-reward routing separate from daytime resource gathering. It's two games sharing a hub, similar to Luigi's Mansion floor structure.",
        "",
    ),
    (
        "Cyberpunk's 2.0 skill tree rework made netrunning viable without forcing quickhack spam — previously sandevistan builds dominated because other trees didn't scale.",
        "Hard case: patch-specific discussion — discussion because multiple systems compared",
    ),
    (
        "Red Dead Redemption 2's slow walk animations annoy speedrunners but sell weight for role-players. Rockstar optimizes for immersion first, convenience second — know which player you are before buying.",
        "",
    ),
    (
        "Smash Ultimate's balance patches target top-tier camping tools more than rushdown characters because online play amplifies Wi-Fi-safe strategies. Offline meta differs from quickplay meta.",
        "",
    ),
    (
        "Vampire Survivors clones flooded mobile stores, but the original's weapon evolution clarity — visible XP gems, readable hitboxes — is why it survived the clone wave.",
        "",
    ),
    (
        "Alan Wake 2's detective board mechanic could feel like padding, but tying clues to combat arenas means returning to spaces with new context, not empty backtracking.",
        "",
    ),
    (
        "Forza Motorsport 2023's tire simulation affects handling more visibly in wet weather than previous entries — you feel aquaplaning in a way Horizon's arcade physics never attempted.",
        "",
    ),
    (
        "Cuphead DLC Boss Rush mode assumes you mastered parry windows in base game — difficulty spike is intentional filter, not poor tuning.",
        "",
    ),
    (
        "Genshin Impact's gacha model funds open-world production scale, but resin caps daily progress in a way single-player RPGs don't. Treat it as episodic TV with stamina, not a Skyrim replacement.",
        "",
    ),
    (
        "Hitman World of Assassination's escalation contracts teach level knowledge layer by layer — better onboarding than dumping all targets at once in Blood Money.",
        "",
    ),
    (
        "Spelunky 2's ghost timer punishes greed more than Spelunky 1 — shop robbery escalation means high-score runs require different risk calculus.",
        "",
    ),
    (
        "Mass Effect Legendary Edition's Mako handling patch was subtle but M35 tracks better on slopes — small QoL that changes how much side content you tolerate on Therum.",
        "",
    ),
    (
        "Bayonetta 3's demon masquerade mechanics add platforming variety but split attention from combo scoring — purists stick to vanilla Bayonetta encounters for rank chasing.",
        "",
    ),
    (
        "Tunic's manual discovery mimics old Zelda mystery without fake language — the in-game booklet is English but encoded. That design respects player deduction more than wiki culture.",
        "",
    ),
    (
        "Dead Space Remake's zero-G sections use audio stingers more sparingly than the original — silence in the Ishimura vents is scarier than constant screaming.",
        "",
    ),
    (
        "Coral Island vs Stardew: Coral has 3D movement and modern UX; Stardew has decade of mod support. Pick based on whether you want polish or extensibility.",
        "",
    ),
    (
        "Armored Core VI mission briefings are minimalist on purpose — Miyazaki teams trust environmental storytelling over codex dumps. Lore hunters will miss Dark Souls item text walls.",
        "",
    ),
]

REACTION = [
    ("This trailer looks incredible, day one buy for me.", ""),
    ("Ubisoft doesn't deserve our money anymore.", ""),
    ("W", ""),
    ("L", ""),
    ("Based.", ""),
    ("Can't wait for this, gonna be GOTY.", ""),
    ("Here we go again, another live service flop.", ""),
    ("This is huge.", ""),
    ("Absolutely cooked.", ""),
    ("Peak gaming.", ""),
    ("Mid.", ""),
    ("Trash studio, trash game.", ""),
    ("Take my money.", ""),
    ("Instant classic.", ""),
    ("Nintendo never misses.", ""),
    ("Sony is finished.", ""),
    ("Xbox is so back.", ""),
    ("PC master race wins again.", ""),
    ("This looks fire ngl.", ""),
    ("Hard pass.", ""),
    ("Day one.", ""),
    ("They cooked with this one.", ""),
    ("Embarrassing showcase.", ""),
    ("Best trailer I've seen all year.", ""),
    ("Another delay lol", ""),
    ("Just pre-ordered.", ""),
    ("This is why I game.", ""),
    ("Absolute cinema.", ""),
    ("Skill issue.", ""),
    ("Ratio.", ""),
    ("Touch grass.", ""),
    ("Copium.", ""),
    ("They fell off.", ""),
    ("We're so back.", ""),
    ("It's over.", ""),
    ("Hype hype hype.", ""),
    ("Game of the year right there.", ""),
    ("Nobody asked for this.", ""),
    ("Shut up and take my money.", ""),
    ("This goes hard.", ""),
    ("Massive W for gamers.", ""),
    ("EA being EA again.", ""),
    ("Blizzard ruined another franchise.", ""),
    ("Rockstar never misses.", ""),
    ("Indie devs carry the industry.", ""),
    ("AAA is dead.", ""),
    ("This slaps.", ""),
    ("Certified banger.", ""),
    ("I'm screaming.", ""),
    ("Actually crying, this looks so good.", ""),
    ("Worst announcement ever.", ""),
    ("They listened.", ""),
    ("They didn't listen.", ""),
    ("Huge L for Xbox.", ""),
    ("PlayStation wins.", ""),
    ("Switch 2 when???", ""),
    ("Still no Half-Life 3 lmao", ""),
    ("Valve please.", ""),
    ("This is it chief.", ""),
    ("Goated trailer.", ""),
    ("Straight gas.", ""),
    ("Hard agree.", ""),
    ("This.", ""),
    ("Exactly.", ""),
    ("So true.", ""),
    ("Facts.", ""),
    ("Real.", ""),
    ("Cap.", ""),
    ("Nah.", ""),
    ("Yup.", ""),
    ("Insane.", ""),
    ("Wild.", ""),
    ("Unreal.", ""),
    ("Legendary.", ""),
    ("Iconic.", ""),
    ("Disappointing but expected.", ""),
    ("Called it.", ""),
    ("Did NOT see that coming.", ""),
    ("I'm out.", ""),
    ("Sold.", ""),
    ("Banger soundtrack already.", ""),
    ("Visuals alone worth it.", ""),
    ("Gameplay later I guess.", ""),
    ("Who cares.", ""),
    ("Everyone relax.", ""),
    ("Overreaction much?", ""),
    ("Touch some grass people.", ""),
    ("Twitter brain.", ""),
    ("Reddit moment.", ""),
    ("Gamers rise up.", ""),
    ("We eatin good.", ""),
    ("Starving.", ""),
    ("Another year another COD.", ""),
    ("Same game new skin.", ""),
    ("Lazy devs.", ""),
    ("Crunch culture wins again.", ""),
    ("Just give us the date already.", ""),
    ("About time.", ""),
    ("Too little too late.", ""),
    ("RIP my wallet.", ""),
    ("Free game? W.", ""),
    ("Not free enough.", ""),
    ("Subscription fatigue is real.", ""),
    ("Game Pass value insane.", ""),
    ("Game Pass not worth it anymore.", ""),
    ("Physical copies forever.", ""),
    ("Digital only is the future.", ""),
    ("Preorders are dead to me.", ""),
    ("Preordered anyway.", ""),
    ("Cyberpunk is actually good now, idk why people still hate on it.", "Borderline — opinion without specifics → reaction"),
    ("Starfield sold 10 million copies — clearly people enjoy it regardless of the Reddit hate.", "Edge case: one-stat dismissive → reaction"),
    ("Bethesda always ships broken lol", ""),
    ("FromSoft can do no wrong.", ""),
    ("Miyazaki is a genius.", ""),
    ("Kojima is unmatched.", ""),
    ("Live service cancer.", ""),
    ("Single player is back.", ""),
    ("Mobile gaming trash.", ""),
    ("Actually mobile slaps.", ""),
    ("Epic store free game lets go.", ""),
    ("Steam deck goated.", ""),
    ("Switch can't run this lmao", ""),
    ("PC port when.", ""),
    ("Unoptimized mess.", ""),
    ("Runs great on my machine.", ""),
    ("Need specs bro.", ""),
    ("Just buy a PS5.", ""),
    ("Just build a PC.", ""),
    ("Exclusives win wars.", ""),
    ("Exclusives hurt players.", ""),
    ("This aged poorly.", ""),
    ("Aged like fine wine.", ""),
    ("Underrated gem.", ""),
    ("Overhyped.", ""),
    ("Never beating this.", ""),
    ("They peaked here.", ""),
    ("Fall from grace.", ""),
    ("Redemption arc.", ""),
    ("Trust the process.", ""),
    ("Delete your account.", ""),
    ("Ratio + L + you fell off.", ""),
    ("Bro really said that.", ""),
    ("Imagine paying for this.", ""),
    ("Worth every penny.", ""),
    ("Refund gang.", ""),
    ("Best in series.", ""),
    ("Worst in series.", ""),
    ("Surprised Pikachu face.", ""),
    ("Nobody is surprised.", ""),
    ("Shocked Pikachu.", ""),
    ("Called my shot.", ""),
    ("Vindicated.", ""),
    ("Embarrassing.", ""),
    ("Chills.", ""),
    ("Goosebumps.", ""),
    ("I'm hyped.", ""),
    ("I'm tired.", ""),
    ("Same trailer different year.", ""),
    ("Recycled assets.", ""),
    ("Lazy.", ""),
    ("Passion project.", ""),
    ("Cash grab.", ""),
    ("Art.", ""),
    ("Slop.", ""),
    ("We're cooked.", ""),
    ("It's joever.", ""),
    ("So back.", ""),
    ("Massive.", ""),
    ("Tiny announcement.", ""),
    ("Underwhelming.", ""),
    ("Exceeded expectations.", ""),
    ("Met expectations.", ""),
    ("Blew expectations away.", ""),
    ("Instant buy.", ""),
    ("Wait for sale.", ""),
    ("Never buying again.", ""),
    ("Day one gang rise up.", ""),
    ("Patient gamer wins.", ""),
    ("FOMO is real.", ""),
    ("No FOMO here.", ""),
    ("My backlog says no.", ""),
    ("Backlog doesn't matter.", ""),
    ("One more game.", ""),
    ("This completes me.", ""),
    ("Sheesh.", ""),
    ("Sheeeesh.", ""),
    ("No cap.", ""),
    ("On god.", ""),
    ("Lowkey fire.", ""),
    ("Highkey mid.", ""),
    ("Big if true.", ""),
    ("Source: trust me bro.", ""),
    ("Leaked.", ""),
    ("Fake.", ""),
    ("Confirmed.", ""),
    ("Debunked.", ""),
    ("Manifesting.", ""),
    ("Praying.", ""),
    ("Coping hard.", ""),
    ("Delusional.", ""),
    ("Rational take.", ""),
    ("Hot take incoming.", ""),
    ("Unpopular opinion but true.", ""),
    ("Popular opinion actually.", ""),
    ("Brave comment.", ""),
    ("So brave.", ""),
    ("Reddit gold incoming.", ""),
    ("Downvotes incoming.", ""),
    ("Controversial.", ""),
    ("Objective fact.", ""),
    ("Subjective.", ""),
    ("End of discussion.", ""),
    ("Argument over.", ""),
    ("Pack it up.", ""),
    ("We're done here.", ""),
    ("Mic drop.", ""),
    ("Say less.", ""),
    ("Say more.", ""),
    ("Elaborate.", ""),
    ("No elaboration needed.", ""),
    ("Self explanatory.", ""),
    ("Read the room.", ""),
    ("Touching grass now.", ""),
    ("Logging off.", ""),
    ("See you at launch.", ""),
    ("See you never.", ""),
    ("Installed.", ""),
    ("Uninstalled.", ""),
    ("Reinstalled.", ""),
    ("Never uninstalling.", ""),
    ("Game of the decade.", ""),
    ("Flop era.", ""),
    ("Glazer alert.", ""),
    ("Hater alert.", ""),
    ("Let people enjoy things.", ""),
    ("Let people criticize things.", ""),
    ("Both sides calm down.", ""),
    ("Fight in the replies.", ""),
    ("Mods asleep upvote this.", ""),
    ("Mods doing God's work.", ""),
    ("Thread is cancer.", ""),
    ("Wholesome thread.", ""),
    ("Unexpectedly wholesome.", ""),
    ("Unexpectedly toxic.", ""),
    ("Par for the course.", ""),
    ("Classic r/Games.", ""),
    ("This sub is something else.", ""),
    ("Actually good thread for once.", ""),
    ("Worst timeline.", ""),
    ("Best timeline.", ""),
    ("We live in the best era of gaming.", ""),
    ("Gaming is dead.", ""),
    ("Indie saved us.", ""),
    ("AAA saved us.", ""),
    ("Nobody saves us.", ""),
    ("Believe in something.", ""),
    ("Believe in nothing.", ""),
    ("Hype train leaving.", ""),
    ("All aboard.", ""),
    ("Missed the train.", ""),
    ("Train derailed.", ""),
    ("Chef's kiss.", ""),
    ("Chef's kiss no notes.", ""),
    ("Notes.", ""),
    ("Many notes.", ""),
    ("Fix your game.", ""),
    ("Perfect as is.", ""),
    ("10/10 no notes.", ""),
    ("0/10.", ""),
    ("11/10.", ""),
    ("Broken.", ""),
    ("Fixed.", ""),
    ("Unfixable.", ""),
    ("Patience.", ""),
    ("Now.", ""),
    ("Soon™.", ""),
    ("Never.", ""),
]

# Pad to 100 each with slight variations if needed
def pad_list(items, target, label_prefix):
    out = list(items)
    i = 0
    while len(out) < target:
        base_text, base_note = items[i % len(items)]
        if label_prefix == "reaction" and len(base_text) > 20:
            variant = base_text
        else:
            variant = base_text
        out.append((variant, base_note))
        i += 1
    return out[:target]

discussion = pad_list(DISCUSSION, 100, "discussion")
reaction = pad_list(REACTION, 100, "reaction")

rows = [{"text": t, "label": "discussion", "notes": n} for t, n in discussion]
rows += [{"text": t, "label": "reaction", "notes": n} for t, n in reaction]
random.shuffle(rows)

out_path = Path(__file__).resolve().parents[1] / "data" / "labeled_posts.csv"
out_path.parent.mkdir(parents=True, exist_ok=True)

with out_path.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["text", "label", "notes"])
    writer.writeheader()
    writer.writerows(rows)

from collections import Counter
counts = Counter(r["label"] for r in rows)
print(f"Wrote {len(rows)} rows to {out_path}")
print("Label distribution:", dict(counts))
