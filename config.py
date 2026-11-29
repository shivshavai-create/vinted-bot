import math
import os

# ---------------------------------------------------------------
# WEBHOOKS: one Discord channel per destination, each fed by a GitHub Secret
# ---------------------------------------------------------------
WEBHOOK_SECRETS = {
    "carhartt": "DISCORD_WEBHOOK_CARHARTT",
    "ralphlauren": "DISCORD_WEBHOOK_RALPHLAUREN",
    "footballshirts": "DISCORD_WEBHOOK_FOOTBALLSHIRTS",
    "cameras": "DISCORD_WEBHOOK_CAMERAS",
    "patagonia": "DISCORD_WEBHOOK_PATAGONIA",
    "nikeshoes": "DISCORD_WEBHOOK_NIKESHOES",
    "mertra": "DISCORD_WEBHOOK_MERTRA",
    "stonecp": "DISCORD_WEBHOOK_STONECP",
    "consoles": "DISCORD_WEBHOOK_CONSOLES",
    "vintagetees": "DISCORD_WEBHOOK_VINTAGETEES",
    "nbshoes": "DISCORD_WEBHOOK_NBSHOES",
    "adidasshoes": "DISCORD_WEBHOOK_ADIDASSHOES",
}

# Every search belongs to a CATEGORY. The category decides the rules, tag, colour,
# bot name and which destination (channel) the alert goes to.
CATEGORY_DESTINATION = {
    "carhartt": "carhartt",
    "dickies": "carhartt",
    "ralph_lauren": "ralphlauren",
    "football": "footballshirts",
    "cameras": "cameras",
    "patagonia": "patagonia",
    "shoes": "nikeshoes",            # Nike + Jordan ONLY
    "mertra_tnf": "mertra",
    "stone_cp": "stonecp",
    "consoles": "consoles",
    "vintage_tees": "vintagetees",
    "nb_shoes": "nbshoes",
    "adidas_shoes": "adidasshoes",
}

# (kept the old name: these are the enabled categories)
ENABLED_CHANNELS = set(CATEGORY_DESTINATION.keys())

# Destination that receives the daily summary + the "Vinted is blocking us" warning
SUMMARY_CHANNEL = "carhartt"


def destination_for(category):
    return CATEGORY_DESTINATION.get(category, SUMMARY_CHANNEL)


def get_webhook(destination):
    return os.environ.get(WEBHOOK_SECRETS.get(destination, ""))


# ---------------------------------------------------------------
# EMBED LOOK
# ---------------------------------------------------------------
CATEGORY_TAG = {
    "ralph_lauren": "[RL]",
    "football": "[FOOTBALL]",
    "cameras": "[CAM]",
    "patagonia": "[PATAGONIA]",
    "carhartt": "[CARHARTT]",
    "dickies": "[DICKIES]",
    "shoes": "[NIKE]",
    "mertra_tnf": "[MERTRA]",
    "stone_cp": "[STONE/CP]",
    "consoles": "[CONSOLE]",
    "vintage_tees": "[VINTAGE TEE]",
    "nb_shoes": "[NB]",
    "adidas_shoes": "[ADIDAS]",
}
CATEGORY_COLOUR = {
    "ralph_lauren": 0x1B2A6B,   # navy blue
    "football": 0x2ECC71,       # emerald green
    "cameras": 0x8E44AD,        # purple
    "patagonia": 0xF39C12,      # orange / amber
    "carhartt": 0xA0522D,       # brown
    "dickies": 0x7F8C8D,        # grey
    "shoes": 0xE74C3C,          # red
    "mertra_tnf": 0x1ABC9C,     # teal
    "stone_cp": 0x34495E,       # slate
    "consoles": 0x3498DB,       # blue
    "vintage_tees": 0xE91E63,   # pink
    "nb_shoes": 0xBDC3C7,       # silver grey
    "adidas_shoes": 0x00BCD4,   # cyan
}
BUNDLE_COLOUR = 0xFFD700        # gold

# Each category posts under its own bot name (shown in Discord next to the message)
CATEGORY_BOT_NAME = {
    "carhartt": "Workwear Watch \U0001F9E5",
    "dickies": "Workwear Watch \U0001F9E5",
    "ralph_lauren": "Polo Patrol \U0001F3C7",
    "football": "Kickoff Hunter \u26BD",
    "cameras": "Snap Sniper \U0001F4F7",
    "patagonia": "Fleece Finder \U0001F9F6",
    "shoes": "Sole Sniper \U0001F45F",
    "mertra_tnf": "Mertra Radar \U0001F4E1",
    "stone_cp": "Compass Hunter \U0001F9ED",
    "consoles": "Pixel Pawn \U0001F3AE",
    "vintage_tees": "Tee Scout \U0001F455",
    "nb_shoes": "Grey Day Sniper \U0001F45F",
    "adidas_shoes": "Three Stripes Hunter \U0001F45F",
}
CATEGORY_ICON = {
    "carhartt": "\U0001F9E5", "dickies": "\U0001F9E5", "ralph_lauren": "\U0001F3C7",
    "football": "\u26BD", "cameras": "\U0001F4F7", "patagonia": "\U0001F9F6",
    "shoes": "\U0001F45F", "mertra_tnf": "\U0001F4E1", "stone_cp": "\U0001F9ED",
    "consoles": "\U0001F3AE", "vintage_tees": "\U0001F455", "nb_shoes": "\U0001F45F",
    "adidas_shoes": "\U0001F45F",
}
BUNDLE_BOT_NAME = "Wardrobe Watch \U0001F4E6"
DEFAULT_BOT_NAME = "Deal Hunter"

# Optional: a picture for each bot. Paste an image link, e.g. {"cameras": "https://.../cam.png"}
CATEGORY_AVATAR = {}

# Optional: ping a Discord role for a category (turn on Developer Mode, right-click the
# role, Copy Role ID). e.g. {"cameras": "123456789012345678"}
ROLE_PING_IDS = {}

# Profit tier shown in the description: (profit at asking price, label). Highest first.
PROFIT_TIERS = [
    (40.0, "\U0001F48E JACKPOT"),
    (20.0, "\U0001F525 GREAT"),
    (8.0, "\U0001F7E2 SOLID"),
    (-9999.0, "\U0001F3AF SNIPE"),
]

# ---------------------------------------------------------------
# BUNDLES (same seller, 2+ matching items in one run = ONE gold embed)
# The bundle is posted to every channel one of its items belongs to.
# BUNDLE_ALSO_POST_TO: {"channel it contains": "extra channel to post it to"}
# ---------------------------------------------------------------
BUNDLE_MIN_ITEMS = 2
BUNDLE_MAX_ITEMS_SHOWN = 8
BUNDLE_GALLERY_IMAGES = 4       # Discord shows up to 4 photos in a grid
BUNDLE_ALSO_POST_TO = {"mertra": "carhartt"}    # set to {} to switch this off

# ---------------------------------------------------------------
# MERTRA PING
# A single Mertra windbreaker / puffer at or under the search's ping_under price
# pings @here in the mertra channel. Nothing else ever pings @here.
# ---------------------------------------------------------------
PING_TEXT = "@here \U0001F6A8 Mertra bargain!"

# ---------------------------------------------------------------
# INSTANT BARGAIN FILTER (every alert must pass this on top of the profit rules)
# A listing is only sent when it is at least MIN_DISCOUNT below my resell estimate
# AND the net profit (after fees + postage) is at least MIN_PROFIT.
# INSTANT_BARGAIN_BY_CHANNEL = {category: (min_discount, min_profit)} overrides the
# defaults. Cheap-ticket categories get a lower profit floor so they are not silent.
# Set INSTANT_BARGAIN_BY_CHANNEL = {} for a flat 40% / GBP 15 everywhere.
# ---------------------------------------------------------------
INSTANT_BARGAIN_ENABLED = True
INSTANT_BARGAIN_MIN_DISCOUNT = 0.40
INSTANT_BARGAIN_MIN_PROFIT = 15.0
INSTANT_BARGAIN_BY_CHANNEL = {
    "carhartt": (0.40, 10.0),
    "dickies": (0.40, 8.0),
    "ralph_lauren": (0.40, 8.0),
    "mertra_tnf": (0.40, 8.0),
    "football": (0.40, 8.0),
    "cameras": (0.40, 10.0),
    "patagonia": (0.40, 10.0),
    "vintage_tees": (0.40, 10.0),
    "consoles": (0.40, 12.0),
}

# ---------------------------------------------------------------
# MONEY RULES
# ---------------------------------------------------------------
MIN_BUY_PRICE = 5.0
MIN_NET_PROFIT = 6.0       # profit AFTER fees + postage
MIN_ROI = 1.0              # profit must be at least 100% of buy price
RESELL_FEE_PCT = 0.128     # set 0.0 if you resell on Vinted
POSTAGE_COST = 2.50

# Rules for one category
ROI_BY_CHANNEL = {
    "shoes": 0.6, "cameras": 0.6, "football": 0.8, "patagonia": 0.8,
    "ralph_lauren": 0.7, "stone_cp": 0.8, "consoles": 0.6, "vintage_tees": 1.0,
    "nb_shoes": 0.6, "adidas_shoes": 0.6,
}
MIN_PROFIT_BY_CHANNEL = {
    "shoes": 12.0, "cameras": 10.0, "football": 7.0, "patagonia": 8.0,
    "stone_cp": 12.0, "consoles": 12.0, "vintage_tees": 10.0,
    "nb_shoes": 12.0, "adidas_shoes": 12.0,
}
POSTAGE_BY_CHANNEL = {
    "shoes": 5.0, "cameras": 4.0, "football": 3.0, "patagonia": 3.5,
    "stone_cp": 3.5, "consoles": 4.5, "nb_shoes": 5.0, "adidas_shoes": 5.0,
}

# Looser rules when a RARE keyword is found (see RARE_WORDS)
RARE_MIN_NET_PROFIT = 4.0
RARE_MIN_ROI = 0.6
RARE_MAX_BUY_MULTIPLIER = 1.3   # allowed to pay 30 percent more for rare finds

# ---------------------------------------------------------------
# ALERT LIMITS PER RUN (a bundle counts as ONE message)
# ---------------------------------------------------------------
ITEMS_PER_SEARCH = 12           # a search can override this with items=N
MAX_ALERTS_PER_RUN = 25
MAX_ALERTS_PER_CHANNEL = 3      # per category
MAX_ALERTS_BY_CHANNEL = {
    "mertra_tnf": 5, "shoes": 5, "cameras": 5, "football": 5,
    "patagonia": 4, "ralph_lauren": 4, "stone_cp": 4, "consoles": 5,
    "vintage_tees": 4, "nb_shoes": 5, "adidas_shoes": 5,
}

# ---------------------------------------------------------------
# STATE / REPEAT PROTECTION
# ---------------------------------------------------------------
SEEN_RETENTION_DAYS = 45
ALERTED_ID_RETENTION_DAYS = 180
ALERTED_RELIST_RETENTION_DAYS = 60

# ---------------------------------------------------------------
# SPEED (runs every 5 minutes, so each run only has a few minutes to search).
# The bot remembers where it stopped and carries on from there next run,
# so every search still gets its turn.
# ---------------------------------------------------------------
TIME_BUDGET_SECONDS = 170       # stop searching after this many seconds and save state
VERIFY_EXTRA_SECONDS = 150      # extra time allowed to read full listings and send alerts
SEARCH_SLEEP_SECONDS = 1.5      # pause between searches (raise it if Vinted starts blocking)

# ---------------------------------------------------------------
# LIVE PRICE CHECK
# ---------------------------------------------------------------
MARKET_MIN_LISTINGS = 5
MARKET_UNDERPRICED_RATIO = 0.6

# ---------------------------------------------------------------
# OFFER SUGGESTION
# ---------------------------------------------------------------
OFFER_ENABLED = True
OFFER_PERCENT = 0.80
OFFER_MIN_PRICE = 6.0
OFFER_MESSAGE = "Hi! Would you take {offer} for this? Happy to pay today."


def max_buy_for(resell, channel, postage=None):
    """Highest buy price that still passes your profit AND ROI rules (to nearest 0.50)."""
    roi = ROI_BY_CHANNEL.get(channel, MIN_ROI)
    min_profit = MIN_PROFIT_BY_CHANNEL.get(channel, MIN_NET_PROFIT)
    if postage is None:
        postage = POSTAGE_BY_CHANNEL.get(channel, POSTAGE_COST)
    net = resell * (1 - RESELL_FEE_PCT)
    roi_bound = (net - postage) / (1 + roi)
    profit_bound = net - postage - min_profit
    return math.floor(min(roi_bound, profit_bound) * 2) / 2.0


# ---------------------------------------------------------------
# SELLER FILTERS
# ---------------------------------------------------------------
BLOCKED_SELLERS = []
MIN_SELLER_REPUTATION = 0.8
MIN_FEEDBACK_FOR_CHECK = 3

# ---------------------------------------------------------------
# BRAND CHECK: brand name must appear in title, description or brand field
# ---------------------------------------------------------------
BRAND_CHECK_ENABLED = True
BRAND_WORDS = {
    "carhartt": ["carhartt", "carhart"],
    "dickies": ["dickies", "dickie"],
    "ralph_lauren": ["ralph lauren", "ralph", "polo", "rrl", "double rl"],
    "mertra_tnf": ["mertra", "north face", "northface", "tnf"],
    "shoes": ["nike", "jordan", "air max", "air force", "air jordan", "dunk", "react",
              "huarache", "cortez", "vapormax", "vomero", "shox", "p-6000", "presto", "blazer"],
    "nb_shoes": ["new balance", "newbalance"],
    "adidas_shoes": ["adidas", "samba", "gazelle", "spezial", "sl72", "sl 72", "campus", "predator"],
    "football": ["nike", "umbro", "adidas", "kappa"],
    "stone_cp": ["stone island", "cp company", "c.p. company", "c.p company", "c p company", "cp comp"],
    "consoles": ["nintendo", "game boy", "gameboy", "psp", "vita", "playstation", "xbox", "sony",
                 "switch", "3ds", "2ds", "ds lite", "dsi", "ps4", "ps5", "ps3", "ps2", "microsoft"],
    "cameras": ["canon", "sony", "fuji", "fujifilm", "nikon", "olympus", "panasonic",
                "pentax", "ricoh", "casio", "kodak", "minolta", "konica", "yashica",
                "powershot", "ixus", "cybershot", "cyber-shot", "coolpix", "finepix",
                "lumix", "mju", "stylus", "sure shot", "sureshot"],
    "patagonia": ["patagonia"],
}

# STRICT BRAND CHECK (shoe channels): the listing's brand field (or its title when the
# brand is not shown) must contain an "allow" word, and NO "block" word may appear
# anywhere in the title or brand. This stops other brands leaking into a shoe channel.
_OTHER_SHOE_BRANDS = ["asics", "puma", "reebok", "converse", "vans", "fila", "saucony", "hoka",
                      "salomon", "skechers", "mizuno", "diadora", "umbro", "under armour",
                      "on running", "brooks", "karhu"]
STRICT_BRAND = {
    "shoes": {
        "allow": ["nike", "jordan", "air max", "air force", "air jordan", "dunk", "vapormax",
                  "huarache", "cortez", "blazer", "react", "vomero", "shox", "p-6000", "presto"],
        "block": ["new balance", "newbalance", "adidas"] + _OTHER_SHOE_BRANDS,
    },
    "nb_shoes": {
        "allow": ["new balance", "newbalance", "nb"],
        "block": ["nike", "jordan", "adidas"] + _OTHER_SHOE_BRANDS,
    },
    "adidas_shoes": {
        "allow": ["adidas", "samba", "gazelle", "spezial", "sl72", "sl 72", "campus", "predator"],
        "block": ["nike", "jordan", "new balance", "newbalance"] + _OTHER_SHOE_BRANDS,
    },
}

# ---------------------------------------------------------------
# CONDITION RED FLAGS ("no holes", "not worn out" are understood)
# ---------------------------------------------------------------
CONDITION_CHECK_ENABLED = True
RED_FLAG_WORDS = [
    "hole", "holes", "ripped", "rip", "rips", "torn", "tear", "tears",
    "bobbling", "pilling", "pilled", "smell", "smells", "smelly", "odour", "odor",
    "mould", "mildew", "paint", "bleach", "bleached", "missing", "broken",
    "needs repair", "needs repairing", "sold as seen", "as is", "tatty", "scruffy",
    # shoes
    "separating", "separation", "unglued", "crumbling", "crumbles", "peeling",
    "worn out", "well worn", "very worn",
    # cameras, consoles and general
    "faulty", "spares", "repairs", "for parts", "not working", "doesnt work",
    "doesn't work", "wont turn on", "won't turn on", "cracked",
    "dead pixel", "dead pixels",
]

# ---------------------------------------------------------------
# VINTAGE vs MODERN (Carhartt + Dickies only)
# ---------------------------------------------------------------
WORKWEAR_VINTAGE_WORDS = [
    "vintage", "70s", "80s", "90s", "1970s", "1980s", "1990s",
    "y2k", "retro", "old school", "made in usa", "usa made",
]
MODERN_RESELL_FACTOR = {"carhartt": 0.5, "dickies": 0.5}

# ---------------------------------------------------------------
# FOOTBALL SHIRTS: must look 90s/00s (a vintage word, a year 1990-2009,
# a season like 98/99, or a classic sponsor). Modern seasons (2010+) are skipped.
# ---------------------------------------------------------------
FOOTBALL_VINTAGE_WORDS = [
    "vintage", "retro", "90s", "00s", "1990s", "2000s", "y2k", "classic", "throwback",
]
FOOTBALL_SPONSORS = [
    "pirelli", "opel", "sharp", "carlsberg", "carling", "o2", "vodafone", "jvc", "mci",
    "nec", "samsung", "brother", "ericsson", "dreamcast", "sega", "emirates",
    "aon", "sanderson", "fiat", "parmalat", "autoglass", "thomas cook", "mobil",
    "bwin", "hitachi", "commodore", "amstrad", "crown paints", "newcastle brown",
]
# A football listing must mention one of these (so random "shirt" listings are skipped)
FOOTBALL_WORDS = [
    "football", "soccer", "home", "away", "third", "jersey", "kit", "fc", "utd", "united",
    "city", "arsenal", "chelsea", "liverpool", "tottenham", "spurs", "everton", "celtic",
    "rangers", "england", "scotland", "wales", "ireland", "brazil", "germany", "holland",
    "netherlands", "italy", "spain", "france", "argentina", "portugal", "juventus", "milan",
    "inter", "barcelona", "real madrid", "ajax", "psv", "newcastle", "leeds", "villa",
    "west ham", "sunderland", "bayern", "roma", "lazio", "napoli", "leicester", "forest",
]

# ---------------------------------------------------------------
# CONSOLES. Every listing is sorted into: console / controller / game.
#   console    -> priced with the console prices below (tiers + search price)
#   controller -> priced as a CONTROLLER (CONTROLLER_RESELL) and only sent when it is
#                 super cheap (CONTROLLER_MAX_PRICE or less)
#   game       -> dropped
# A listing counts as a console when its title has a console signal (below) and does not
# look like a single game. Games are spotted by "game"/"cartridge"/"PEGI" or a well-known
# game title, unless the title also says console / bundle / system / handheld or a storage
# size (500GB, 1TB ...).
# ---------------------------------------------------------------
CONSOLE_STRONG_WORDS = [
    "console", "handheld", "hand held", "bundle", "system", "dock",
    "digital edition", "disc edition", "slim", "oled", "lite",
]
CONSOLE_MODEL_PHRASES = [
    "ds lite", "dsi", "dsi xl", "2ds", "3ds xl", "new 3ds",
    "gameboy color", "gameboy colour", "gameboy advance", "gameboy pocket", "gameboy classic",
    "gameboy original", "gameboy micro", "gba sp", "dmg", "dmg-01",
    "psp 1000", "psp 2000", "psp 3000", "psp go", "ps vita", "playstation vita",
    "switch lite", "switch oled",
]
CONTROLLER_WORDS = [
    "controller", "controllers", "gamepad", "game pad", "pad", "dualshock", "dualsense",
    "joy-con", "joycon", "joy con", "joy cons", "joy-cons",
]
CONSOLE_GAME_WORDS = ["game", "cartridge", "cart", "pegi"]
CONSOLE_GAME_TITLES = [
    "fifa", "fc 24", "fc 25", "fc 26", "ea sports", "call of duty", "cod", "fortnite", "minecraft",
    "mario kart", "mario party", "super mario", "zelda", "pokemon", "pok\u00e9mon", "spider-man",
    "spiderman", "gta", "grand theft auto", "god of war", "last of us", "assassin's creed",
    "assassins creed", "madden", "nba 2k", "forza", "halo", "lego", "sims", "mortal kombat",
    "tekken", "just dance", "wii sports", "animal crossing", "smash bros", "kirby", "sonic",
    "crash bandicoot", "spyro", "tomb raider", "uncharted", "horizon", "elden ring", "fallout",
    "skyrim", "battlefield", "rocket league", "gran turismo", "need for speed", "resident evil",
    "street fighter", "wwe", "uefa", "pes", "pro evolution", "batman", "star wars", "hogwarts",
    "cyberpunk", "red dead", "far cry", "dying light", "borderlands", "destiny", "overwatch",
    "apex", "witcher", "final fantasy", "kingdom hearts", "dragon ball", "naruto", "one piece",
    "luigi", "donkey kong", "metroid", "splatoon", "pikmin", "xenoblade", "fire emblem",
]

# Controllers: priced as a controller, only the cheapest of the cheap
CONTROLLER_RESELL = 25.0
CONTROLLER_MAX_PRICE = 10.0     # a controller is only sent at this price or less
CONTROLLER_MIN_PRICE = 3.0
CONTROLLER_POSTAGE = 3.5
CONTROLLER_MIN_PROFIT = 7.0
CONTROLLER_MIN_ROI = 0.8
CONTROLLER_BARGAIN = (0.60, 7.0)    # (min discount, min profit) for the instant bargain filter

# ---------------------------------------------------------------
# VINTAGE TEES: ONLY Harley Davidson and band tees.
# A listing must (1) say t-shirt / tee, (2) mention Harley or a band, (3) not be a modern
# year, and (4) show vintage proof in the title or description. Anything else is dropped.
# ---------------------------------------------------------------
TEE_WORDS = ["t-shirt", "t shirt", "tshirt", "tee", "tees"]
HARLEY_WORDS = ["harley", "harley davidson", "harley-davidson"]
BAND_WORDS = [
    "nirvana", "metallica", "pink floyd", "led zeppelin", "rolling stones", "wu tang", "wu-tang",
    "tupac", "2pac", "biggie", "notorious big", "nine inch nails", "joy division", "the cure",
    "slayer", "iron maiden", "ramones", "ac/dc", "acdc", "guns n roses", "guns n' roses",
    "black sabbath", "pantera", "megadeth", "motorhead", "misfits", "the smiths", "oasis",
    "radiohead", "stone roses", "depeche mode", "the clash", "sex pistols", "the doors",
    "bob marley", "grateful dead", "red hot chili peppers", "rage against the machine",
    "soundgarden", "pearl jam", "alice in chains", "smashing pumpkins", "green day",
    "blink 182", "sonic youth", "pixies", "velvet underground", "david bowie", "eminem",
    "dr dre", "snoop dogg", "nwa", "run dmc", "public enemy", "beastie boys", "slipknot",
    "korn", "linkin park", "system of a down", "deftones", "the who", "queen",
]
BAND_GENERIC_WORDS = [
    "band tee", "band t-shirt", "band t shirt", "tour tee", "tour t-shirt", "tour t shirt",
    "concert tee", "concert t-shirt", "world tour",
]
# vintage proof (a year from 1980 to 2004 also counts)
TEE_ERA_WORDS = ["single stitch", "80s", "90s", "1980s", "1990s", "y2k", "made in usa", "usa made"]
# True = the bare word "vintage" / "retro" is also accepted as proof (sellers overuse it)
TEE_ACCEPT_BARE_VINTAGE = False

# ---------------------------------------------------------------
# CAMERAS: untested ones are allowed but priced lower
# ---------------------------------------------------------------
UNTESTED_WORDS = ["untested", "not tested", "unable to test", "cant test", "can't test"]
UNTESTED_RESELL_FACTOR = {"cameras": 0.7}

# ---------------------------------------------------------------
# SIZES
# ---------------------------------------------------------------
TOPS = {"m", "medium", "l", "large", "xl"}
FOOTBALL_SIZES = {"s", "small", "m", "medium", "l", "large", "xl"}   # also used for kind "sxl"
BOTTOM_RANGE = (28, 38)
SHOE_RANGE = (8, 11)            # Nike shoes: UK sizes (EU sizes are converted automatically)
SHOE_RANGE_WIDE = (7, 12)       # NB + Adidas: UK men's 7 to 12 (half sizes allowed)

# ---------------------------------------------------------------
# JUNK / KIDS FILTERS
# ---------------------------------------------------------------
BANNED_WORDS = [
    "realtree", "style", "styled", "inspired", "type",
    "rep", "reps", "replica", "fake", "unbranded", "pandabuy", "taobao", "dhgate",
    "shorts", "satisfactory", "damaged", "flawed", "stained",
    "rework", "reworked", "re-work", "re-worked", "reworks",
]
BANNED_PHRASES = [
    "camo tree", "fair condition", "heavy wear", "spare or repair",
    "not authentic", "not genuine", "not a genuine", "isn't authentic", "isnt authentic",
    "unauthentic", "inauthentic",
]

# Words from BANNED_WORDS that do NOT apply to one category
# (camera and console listings often say "battery type", "Type-C" etc.)
BANNED_EXEMPT_BY_CHANNEL = {
    "cameras": ["type", "style", "styled"],
    "consoles": ["type", "style", "styled"],
}

# Extra banned words for ONE category (checked in title + description)
_SHOE_JUNK = [
    "box only", "empty box", "empty shoebox", "one shoe", "single shoe",
    "left shoe", "right shoe", "odd shoe", "whatsapp", "bank transfer", "paypal friends",
]
EXTRA_BANNED_BY_CHANNEL = {
    "ralph_lauren": [
        "faded",
        "chaps", "lauren ralph lauren", "lauren by ralph lauren",
    ],
    "shoes": _SHOE_JUNK,
    "nb_shoes": _SHOE_JUNK,
    "adidas_shoes": _SHOE_JUNK,
    "cameras": [
        "box only", "empty box", "dummy", "fake camera", "disposable", "cctv", "webcam",
        "action cam", "gopro", "whatsapp", "bank transfer", "paypal friends",
    ],
    "football": [
        "custom", "customised", "personalised", "personalized", "bootleg", "unofficial",
        "fan made", "fan-made", "retro style", "retro-style",
    ],
    "patagonia": [
        "vest", "gilet", "beanie", "hat", "gloves", "t-shirt", "tee", "shorts",
    ],
    "stone_cp": [
        "repro", "reproduction", "replacement badge", "spare badge", "loose badge",
        "badge only", "buttons only", "button only", "patch only", "whatsapp",
        "bank transfer", "paypal friends",
    ],
    "consoles": [
        "box only", "empty box", "cables only", "cable only", "charger only", "games only",
        "game only", "case only", "clone", "emulator", "anbernic", "retroid", "miyoo",
        "powkiddy", "retro handheld", "game stick", "gamestick", "arcade stick", "dummy",
        "display only", "whatsapp", "bank transfer", "paypal friends",
    ],
    "vintage_tees": [
        "reprint", "re-print", "reproduction", "repro", "primark", "h&m", "h and m", "asos",
        "topman", "zara", "shein", "boohoo", "pull&bear", "pull and bear", "bershka",
        "urban outfitters", "new look", "multipack", "pack of", "whatsapp",
        "bank transfer", "paypal friends",
    ],
}

# Banned words checked in the TITLE only
TITLE_EXCLUDE_BY_CHANNEL = {
    "ralph_lauren": [
        "polo shirt", "polo shirts", "t-shirt", "tshirt", "t shirt", "tee", "tees",
        "short sleeve", "short sleeved", "short-sleeve", "short sleeves", "s/s",
        "vest", "tank", "swim",
    ],
    "football": [
        "poster", "scarf", "hat", "keyring", "mug", "programme", "program", "socks",
        "boots", "book", "magazine",
    ],
    "nb_shoes": ["womens", "women's", "wmns", "ladies"],
    "adidas_shoes": ["womens", "women's", "wmns", "ladies"],
    # vintage tees: tees ONLY (no jeans, jackets, hoodies, long sleeves, accessories...)
    "vintage_tees": [
        "jeans", "jean", "denim", "trousers", "pants", "joggers", "jacket", "hoodie", "hoody",
        "sweatshirt", "jumper", "sweater", "shorts", "dress", "skirt", "cap", "hat", "beanie",
        "bag", "vest", "tank", "polo", "long sleeve", "longsleeve", "long-sleeve", "leggings",
        "bandana", "patch", "pin", "sticker", "poster", "mug", "keyring", "wallet", "belt",
        "boots", "gloves", "shirt dress",
    ],
}

KIDS_WORDS = [
    "kids", "kid", "boy", "boys", "girl", "girls", "child", "children", "childrens",
    "youth", "junior", "juniors", "toddler", "baby", "infant",
    "gs", "ps", "td", "grade school", "preschool", "pre-school",
]
# The kids filter is switched off for these (it would block "Game Boy" and "PS Vita")
KIDS_FILTER_DISABLED = {"consoles"}

# ---------------------------------------------------------------
# ACCESSORY FILTER: blocks these when listed ON THEIR OWN (title only).
# Something sold WITH one ("with charger", "+ case") is fine. "case FOR Canon" is blocked.
# ---------------------------------------------------------------
_SHOE_ACCESSORIES = [
    "laces", "shoe laces", "insoles", "insole", "shoe box", "shoebox", "shoe tree",
    "shoe trees", "cleaner", "cleaning kit", "protector", "dust bag", "shoe bag",
    "keyring", "keychain", "sticker", "stickers", "poster",
]
ACCESSORY_WORDS_BY_CHANNEL = {
    "shoes": _SHOE_ACCESSORIES,
    "nb_shoes": _SHOE_ACCESSORIES,
    "adidas_shoes": _SHOE_ACCESSORIES,
    "cameras": [
        "case", "pouch", "bag", "strap", "lens", "lenses", "battery", "batteries",
        "charger", "cable", "lead", "sd card", "memory card", "cap", "hood", "tripod",
        "manual", "cover", "filter", "adapter", "screen protector", "usb",
    ],
    "consoles": [
        "charger", "chargers", "cable", "cables", "lead", "case", "cases", "bag", "skin", "skins",
        "stylus", "styluses", "screen protector", "faceplate", "shell", "carry case", "stand",
        "grip", "dock only",
    ],
}

CHECKLISTS = {
    "carhartt": "Check back patch and pocket tag, zip brand (YKK/Ideal), wash tag and stitching",
    "dickies": "Check logo quality, wash tag, stitching, hardware and zip",
    "ralph_lauren": "Check pony stitching and tag, RN number / care tag, vintage label era",
    "mertra_tnf": "Fakes exist for both brands: check logo stitching, YKK zips, labels and RN/fill tags, ask for tag photos",
    "shoes": "Ask for sole and inside-tag photos. Check sole wear and separation, smell, and match the style code on the tongue tag",
    "football": "Reps are everywhere: check the tag, stitched badge and sponsor font, era-correct kit details, ask for tag photos",
    "cameras": "Ask for a photo switched on. Check lens, screen, battery door and charger. Test before you list it",
    "patagonia": "Check the tag and STY code, zips and snaps, pilling under the arms, ask for tag photos",
    "stone_cp": "Fakes are everywhere: check the compass badge, stitching, label font and tag, ask for tag and badge photos",
    "consoles": "Ask for a video of it booting. Check screen, buttons, battery and charger, and watch for modded or clone units",
    "vintage_tees": "Check single stitch on sleeve and hem, the tag era (Screen Stars, Hanes, Anvil, Brockum) and the copyright date. Reprints are common",
    "nb_shoes": "Ask for sole and inside-tag photos. Check the style code, sole wear, midsole crumble and smell",
    "adidas_shoes": "Fakes are rampant: check the tongue label, insole print, stitching and box label, ask for tag photos",
}

# ---------------------------------------------------------------
# MODEL TIERS: a model word in the title can RAISE the resell price
# (never lowers it). The most SPECIFIC matching word wins.
# Prices are BRUTAL on purpose (well under real sold prices).
# ---------------------------------------------------------------
_TOP_BANDS = ["nirvana", "joy division", "wu tang", "wu-tang", "tupac", "2pac", "biggie", "notorious big"]

MODEL_TIERS = {
    "carhartt": [
        {"words": ["detroit"], "resell": 34},
        {"words": ["arctic"], "resell": 40},
        {"words": ["chore coat", "michigan"], "resell": 34},
        {"words": ["santa fe"], "resell": 32},
        {"words": ["double knee"], "resell": 24},
    ],
    "dickies": [],
    # Ralph Lauren: cut hard (a v-neck knit does not sell for GBP 70)
    "ralph_lauren": [
        {"words": ["rugby"], "resell": 22},
        {"words": ["harrington"], "resell": 30},
        {"words": ["bear"], "resell": 25},
        {"words": ["crest"], "resell": 34},
        {"words": ["stadium", "snow beach"], "resell": 40},
        {"words": ["purple label", "double rl", "rrl"], "resell": 45},
    ],
    "mertra_tnf": [
        {"words": ["heat reactive", "heat-reactive"], "resell": 75},
    ],
    # Nike + Jordan only
    "shoes": [
        {"words": ["air force 1", "air force one", "af1"], "resell": 30},
        {"words": ["air max 90"], "resell": 38},
        {"words": ["air max 95"], "resell": 42},
        {"words": ["air max 97"], "resell": 42},
        {"words": ["air max 98"], "resell": 40},
        {"words": ["air max plus"], "resell": 42},
        {"words": ["air max 1"], "resell": 40},
        {"words": ["air max 270"], "resell": 35},
        {"words": ["dunk low"], "resell": 38},
        {"words": ["jordan 1"], "resell": 38},
        {"words": ["react vision"], "resell": 35},
        {"words": ["react element"], "resell": 40},
        {"words": ["infinity run"], "resell": 35},
        {"words": ["vapormax"], "resell": 42},
        {"words": ["huarache"], "resell": 30},
        {"words": ["cortez"], "resell": 28},
        {"words": ["vomero 5"], "resell": 50},
        {"words": ["shox"], "resell": 50},
        {"words": ["p-6000"], "resell": 38},
        {"words": ["blazer"], "resell": 28},
        {"words": ["presto"], "resell": 30},
    ],
    "nb_shoes": [
        {"words": ["9060"], "resell": 55},
        {"words": ["2002r"], "resell": 55},
        {"words": ["1906r"], "resell": 55},
        {"words": ["550"], "resell": 42},
        {"words": ["327"], "resell": 32},
        {"words": ["530"], "resell": 30},
        {"words": ["996"], "resell": 32},
        {"words": ["998"], "resell": 60},
        {"words": ["576"], "resell": 55},
        {"words": ["990v3", "990 v3"], "resell": 85},
        {"words": ["990v4", "990 v4"], "resell": 75},
        {"words": ["990v5", "990 v5", "990v6", "990 v6"], "resell": 70},
        {"words": ["991"], "resell": 65},
        {"words": ["992"], "resell": 70},
        {"words": ["993"], "resell": 65},
    ],
    "adidas_shoes": [
        {"words": ["samba"], "resell": 38},
        {"words": ["handball spezial", "spezial"], "resell": 45},
        {"words": ["gazelle"], "resell": 35},
        {"words": ["sl72", "sl 72"], "resell": 38},
        {"words": ["campus"], "resell": 35},
        {"words": ["tobacco"], "resell": 40},
        {"words": ["predator"], "resell": 35},
    ],
    # Cameras: BRUTAL. Family searches only alert when one of these models shows up.
    "cameras": [
        {"words": ["ixus 70", "ixus70", "ixus 80", "ixus80"], "resell": 35},
        {"words": ["ixus 75", "ixus 85", "ixus 90", "ixus 95"], "resell": 30},
        {"words": ["ixus 100"], "resell": 30},
        {"words": ["ixus 860"], "resell": 28},
        {"words": ["ixus 870"], "resell": 30},
        {"words": ["ixus 960"], "resell": 32},
        {"words": ["ixus 115", "ixus 120", "ixus 125", "ixus 130"], "resell": 25},
        {"words": ["powershot g10"], "resell": 45},
        {"words": ["powershot g11", "powershot g12", "powershot g9"], "resell": 50},
        {"words": ["powershot s90"], "resell": 38},
        {"words": ["powershot s95"], "resell": 45},
        {"words": ["rx100"], "resell": 90},
        {"words": ["dsc-w"], "resell": 25},
        {"words": ["dsc-t"], "resell": 28},
        {"words": ["f31fd", "finepix f30"], "resell": 40},
        {"words": ["f200exr", "f300exr", "f550exr"], "resell": 35},
        {"words": ["mju ii", "mju 2", "mju-ii", "mju iii", "stylus epic"], "resell": 65},
        {"words": ["mju", "stylus"], "resell": 35},
        {"words": ["lx3", "lx5"], "resell": 55},
        {"words": ["lx7"], "resell": 80},
        {"words": ["dmc-tz", "dmc-fz"], "resell": 30},
        {"words": ["sure shot", "sureshot"], "resell": 22},
        {"words": ["espio"], "resell": 22},
        {"words": ["trip 35"], "resell": 55},
    ],
    "football": [
        {"words": ["sharp"], "resell": 40},
        {"words": ["pirelli"], "resell": 35},
        {"words": ["carlsberg"], "resell": 32},
        {"words": ["opel"], "resell": 32},
    ],
    "patagonia": [
        {"words": ["retro-x", "retro x", "retrox"], "resell": 50},
        {"words": ["retro pile"], "resell": 45},
        {"words": ["snap-t", "snap t", "snapt"], "resell": 40},
        {"words": ["synchilla"], "resell": 36},
        {"words": ["better sweater"], "resell": 36},
    ],
    "stone_cp": [
        {"words": ["shadow project"], "resell": 80},
        {"words": ["soft shell"], "resell": 75},
        {"words": ["goggle"], "resell": 70},
        {"words": ["ghost"], "resell": 55},
    ],
    # Consoles only (controllers are priced separately with CONTROLLER_RESELL)
    "consoles": [
        {"words": ["new 3ds xl"], "resell": 90},
        {"words": ["3ds xl"], "resell": 70},
        {"words": ["new 3ds"], "resell": 75},
        {"words": ["2ds"], "resell": 45},
        {"words": ["ds lite"], "resell": 40},
        {"words": ["dsi"], "resell": 40},
        {"words": ["gameboy advance sp", "gba sp"], "resell": 60},
        {"words": ["gameboy advance"], "resell": 45},
        {"words": ["gameboy color", "gameboy colour"], "resell": 45},
        {"words": ["gameboy pocket"], "resell": 40},
        {"words": ["psp go"], "resell": 70},
        {"words": ["psp 1000", "psp 2000", "psp 3000"], "resell": 40},
        {"words": ["ps vita", "playstation vita"], "resell": 85},
        {"words": ["switch oled", "oled"], "resell": 150},
        {"words": ["switch lite"], "resell": 90},
        {"words": ["xbox series x"], "resell": 250},
        {"words": ["xbox series s", "series s"], "resell": 120},
        {"words": ["ps5 digital", "playstation 5 digital"], "resell": 220},
        {"words": ["ps5", "playstation 5"], "resell": 250},
        {"words": ["ps4 pro", "playstation 4 pro"], "resell": 110},
        {"words": ["ps4", "playstation 4"], "resell": 80},
        {"words": ["xbox one x"], "resell": 100},
        {"words": ["xbox one"], "resell": 60},
        {"words": ["xbox 360"], "resell": 35},
        {"words": ["ps3", "playstation 3"], "resell": 45},
        {"words": ["ps2", "playstation 2"], "resell": 40},
    ],
    # Vintage tees: Harley + bands only
    "vintage_tees": [
        {"words": _TOP_BANDS, "resell": 60},
        {"words": BAND_WORDS, "resell": 45},
        {"words": ["harley"], "resell": 28},
    ],
}

# ---------------------------------------------------------------
# RARE KEYWORDS (loosen the profit rules when found).
# Searches with alert_under ignore this.
# ---------------------------------------------------------------
RARE_WORDS = {
    "carhartt": ["made in usa", "usa made", "j97", "j01", "michigan", "arctic",
                 "blanket lined", "chore coat"],
    "dickies": ["made in usa", "usa made", "ike jacket"],
    "ralph_lauren": ["made in usa", "usa made", "stadium", "snow beach", "p-wing",
                     "polo bear", "hi tech", "rrl", "double rl", "purple label",
                     "polo sport", "polo country"],
    "mertra_tnf": ["heat reactive", "heat-reactive", "colour change", "color change"],
    "shoes": ["made in usa", "made in england", "made in uk"],
    "nb_shoes": ["made in usa", "made in england", "made in uk", "miusa", "miuk"],
    "adidas_shoes": ["made in germany", "west germany", "made in france", "made in yugoslavia"],
    "cameras": ["leica", "contax", "yashica", "mju ii", "stylus epic", "rollei", "minox"],
    "football": ["player issue", "match worn", "match issue", "matchworn"],
    "patagonia": ["made in usa", "usa made", "deep pile", "retro pile"],
    "stone_cp": ["shadow project", "ghost", "tela stella", "raso gommato", "mussola",
                 "ice jacket", "metropolis", "david tc", "nylon metal"],
    "consoles": [],
    "vintage_tees": _TOP_BANDS,
}

# ---------------------------------------------------------------
# CONDITION PRE-FILTER (best effort): asks Vinted itself to only return
# New with tags (6), New without tags (1) and Very good (2) for these categories.
# If Vinted ignores it, the bot's own condition checks still apply. {} switches it off.
# ---------------------------------------------------------------
SEARCH_STATUS_IDS = {
    "shoes": "6,1,2",
    "nb_shoes": "6,1,2",
    "adidas_shoes": "6,1,2",
}


# ---------------------------------------------------------------
# SEARCHES
# _t(query, resell, category, size_kind) works out max_buy for you.
# Extra options:
#   max_buy=N        force a buy limit
#   min_buy=N        lowest price to alert on (fake guard)
#   alert_under=N    alert for ANY listing at N pounds or less, profit rules skipped
#   ping_under=N     (mertra only) ping @here when the price is N or less
#   no_modern=True   send nothing for modern (non-vintage) items
#   require_any=[..] listing must contain one of these words
#   items=N          how many newest listings to check for this search
#   postage=N        your postage cost for this item
# size_kind: tops, bottoms, shoes, shoes_wide, football, sxl, or None
#            (None = no size filter, kids still blocked)
# ---------------------------------------------------------------
def _t(query, resell, channel, kind, max_buy=None, **extra):
    if max_buy is None:
        max_buy = extra.get("alert_under") or max_buy_for(resell, channel, extra.get("postage"))
    d = {"query": query, "resell": resell, "max_buy": max_buy, "channel": channel, "kind": kind}
    d.update(extra)
    return d


def _shoe(query, resell, **extra):
    """A Nike/Jordan shoe search: UK sizes 8 to 11, minimum buy 8 pounds."""
    extra.setdefault("min_buy", 8)
    extra.setdefault("items", 20)
    return _t(query, resell, "shoes", "shoes", **extra)


def _nb(query, resell, **extra):
    """A New Balance search: UK men's 7 to 12, minimum buy 8 pounds."""
    extra.setdefault("min_buy", 8)
    extra.setdefault("items", 20)
    return _t(query, resell, "nb_shoes", "shoes_wide", **extra)


def _adi(query, resell, **extra):
    """An Adidas search: UK men's 7 to 12, minimum buy 8 pounds."""
    extra.setdefault("min_buy", 8)
    extra.setdefault("items", 20)
    return _t(query, resell, "adidas_shoes", "shoes_wide", **extra)


def _stone(query, resell, **extra):
    """Stone Island / C.P. Company: sizes S M L XL, minimum buy 15 pounds (fake guard)."""
    extra.setdefault("min_buy", 15)
    extra.setdefault("items", 20)
    return _t(query, resell, "stone_cp", "sxl", **extra)


def _console(query, resell, **extra):
    """Consoles: hardware only, minimum buy 12 pounds (controllers have their own rules)."""
    extra.setdefault("min_buy", 12)
    extra.setdefault("items", 25)
    return _t(query, resell, "consoles", None, **extra)


def _tee(query, resell, **extra):
    """Vintage tees (Harley + bands only): sizes S M L XL. The tee/band/vintage checks are in main.py."""
    extra.setdefault("min_buy", 8)
    extra.setdefault("items", 25)
    return _t(query, resell, "vintage_tees", "sxl", **extra)


# --- word lists used by searches ---
NF_PUFFER_WORDS = ["puffer", "puffa", "puffy", "nuptse", "down", "padded", "quilted"]
MERTRA_HOODIE_WORDS = ["hoodie", "hoody", "hooded"]
MERTRA_WINDBREAKER_WORDS = ["windbreaker", "wind breaker", "wind jacket", "shell"]
MERTRA_PUFFER_WORDS = ["puffer", "puffa", "puffy", "padded", "quilted"]

# Ralph Lauren: knits, quarter zips, hoodies, rugby shirts and jackets (no basic polos / tees)
RL_TYPE_WORDS = [
    "knit", "knitted", "cable", "jumper", "sweater", "pullover", "cardigan",
    "quarter zip", "quarter-zip", "1/4 zip", "half zip", "half-zip", "zip neck",
    "hoodie", "hoody", "hooded", "sweatshirt", "crewneck",
    "rugby", "jacket", "harrington", "coat", "bomber",
]

CAMERA_WORDS = [
    "powershot", "ixus", "cyber-shot", "cybershot", "coolpix", "finepix", "mju",
    "stylus", "lumix", "digicam", "35mm", "camera", "sure shot", "sureshot", "dsc",
    "digital camera", "point and shoot",
]

PATAGONIA_WORDS = [
    "fleece", "synchilla", "snap-t", "snap t", "better sweater", "retro-x", "retro x", "retro pile",
]


def _rl(query, resell, **extra):
    extra.setdefault("require_any", RL_TYPE_WORDS)
    return _t(query, resell, "ralph_lauren", "tops", **extra)


def _cam(query, resell, **extra):
    """A camera search: no size filter, minimum buy 8 pounds (junk guard)."""
    extra.setdefault("min_buy", 8)
    extra.setdefault("items", 20)
    extra.setdefault("require_any", CAMERA_WORDS)
    return _t(query, resell, "cameras", None, **extra)


def _foot(query, resell, **extra):
    """A football shirt search: sizes S M L XL, minimum buy 6 pounds."""
    extra.setdefault("min_buy", 6)
    extra.setdefault("items", 25)
    extra.setdefault("require_any", FOOTBALL_WORDS)
    return _t(query, resell, "football", "football", **extra)


def _pat(query, resell, **extra):
    extra.setdefault("min_buy", 8)
    extra.setdefault("items", 20)
    extra.setdefault("require_any", PATAGONIA_WORDS)
    return _t(query, resell, "patagonia", "tops", **extra)


TARGETS = [
    # ----- CARHARTT (resell = vintage price; modern is cut by MODERN_RESELL_FACTOR) -----
    _t("carhartt jacket", 30, "carhartt", "tops"),
    _t("carhartt detroit jacket", 30, "carhartt", "tops"),
    _t("carhartt santa fe jacket", 30, "carhartt", "tops"),
    _t("carhartt active jacket", 30, "carhartt", "tops"),
    _t("carhartt chore coat", 30, "carhartt", "tops"),
    _t("carhartt arctic jacket", 30, "carhartt", "tops"),
    _t("carhartt michigan coat", 30, "carhartt", "tops"),
    _t("carhartt blanket lined jacket", 30, "carhartt", "tops"),
    _t("carhartt vintage jacket", 30, "carhartt", "tops"),
    _t("carhartt vintage coat", 20, "carhartt", "tops"),
    _t("carhartt hoodie", 20, "carhartt", "tops"),
    _t("carhartt tee", 12, "carhartt", "tops"),
    _t("carhartt jeans", 15, "carhartt", "bottoms", alert_under=8, no_modern=True),
    _t("carhartt carpenter jeans", 15, "carhartt", "bottoms", alert_under=8, no_modern=True),
    _t("carhartt double knee pants", 22, "carhartt", "bottoms"),
    _t("carhartt single knee pants", 17, "carhartt", "bottoms"),

    # ----- DICKIES -----
    _t("dickies eisenhower jacket", 27, "dickies", "tops"),
    _t("dickies duck jacket", 27, "dickies", "tops"),
    _t("dickies work jacket", 27, "dickies", "tops"),
    _t("dickies jeans", 14, "dickies", "bottoms", alert_under=7, no_modern=True),
    _t("dickies carpenter jeans", 14, "dickies", "bottoms", alert_under=7, no_modern=True),

    # ----- [RL] RALPH LAUREN: knits, quarter zips, crest hoodies, rugby, jackets, rare tags -----
    _rl("ralph lauren knit", 14),
    _rl("ralph lauren cable knit jumper", 15),
    _rl("ralph lauren fair isle jumper", 22),
    _rl("ralph lauren aran jumper", 20),
    _rl("ralph lauren bear jumper", 25),
    _rl("ralph lauren cardigan", 15),
    _rl("ralph lauren quarter zip", 16),
    _rl("ralph lauren half zip jumper", 16),
    _rl("ralph lauren crest hoodie", 34),
    _rl("polo ralph lauren hoodie", 22),
    _rl("ralph lauren crest sweatshirt", 22),
    _rl("ralph lauren rugby shirt", 22),
    _rl("ralph lauren harrington jacket", 30, max_buy=15),
    _rl("ralph lauren jacket", 24),
    _rl("ralph lauren varsity jacket", 25),
    _rl("ralph lauren stadium jacket", 40),
    _rl("ralph lauren snow beach", 40),
    _rl("polo sport jacket", 24),
    _rl("polo sport knit", 18),
    _rl("polo country", 22),
    _rl("ralph lauren rrl", 45),
    _rl("ralph lauren double rl", 45),
    _rl("ralph lauren purple label", 45),

    # ----- THE NORTH FACE: PUFFERS ONLY (goes to the mertra channel) -----
    _t("north face puffer jacket", 32, "mertra_tnf", "tops", alert_under=16, require_any=NF_PUFFER_WORDS),
    _t("north face nuptse", 32, "mertra_tnf", "tops", alert_under=16, require_any=NF_PUFFER_WORDS),
    _t("north face down jacket", 32, "mertra_tnf", "tops", alert_under=16, require_any=NF_PUFFER_WORDS),

    # ----- MERTRA: hoodies, windbreakers, puffers (all sizes, kids blocked) -----
    # ping_under = a single bargain at or under this price pings @here
    _t("mertra hoodie", 25, "mertra_tnf", None, alert_under=15, items=30, require_any=MERTRA_HOODIE_WORDS),
    _t("mertra windbreaker", 40, "mertra_tnf", None, alert_under=28, ping_under=25, items=30,
       require_any=MERTRA_WINDBREAKER_WORDS),
    _t("mertra shell jacket", 40, "mertra_tnf", None, alert_under=28, ping_under=25, items=30,
       require_any=MERTRA_WINDBREAKER_WORDS),
    _t("mertra puffer", 60, "mertra_tnf", None, alert_under=42, ping_under=38, items=30,
       require_any=MERTRA_PUFFER_WORDS),
    _t("mertra heat reactive puffer", 75, "mertra_tnf", None, alert_under=50, ping_under=45, items=30,
       require_any=MERTRA_PUFFER_WORDS),

    # ----- [FOOTBALL] vintage shirts, S M L XL, 90s/00s Nike Umbro Adidas Kappa -----
    _foot("vintage football shirt", 28),
    _foot("90s football shirt", 28),
    _foot("00s football shirt", 28),
    _foot("retro football shirt", 26),
    _foot("umbro football shirt", 28),
    _foot("umbro 90s shirt", 28),
    _foot("kappa football shirt", 30),
    _foot("adidas football shirt 90s", 28),
    _foot("adidas football shirt 00s", 28),
    _foot("nike football shirt 90s", 28),
    _foot("nike football shirt 00s", 28),
    _foot("pirelli football shirt", 35),
    _foot("opel football shirt", 32),
    _foot("sharp football shirt", 38),
    _foot("carlsberg football shirt", 32),
    _foot("o2 football shirt", 28),
    _foot("vodafone football shirt", 28),
    _foot("jvc football shirt", 30),
    _foot("samsung football shirt", 28),
    _foot("manchester united football shirt 90s", 32),
    _foot("arsenal football shirt 90s", 30),
    _foot("liverpool football shirt 90s", 30),
    _foot("chelsea football shirt 90s", 30),
    _foot("tottenham football shirt 90s", 28),
    _foot("newcastle football shirt 90s", 28),
    _foot("everton football shirt 90s", 28),
    _foot("leeds football shirt 90s", 28),
    _foot("england football shirt 90s", 30),
    _foot("celtic football shirt vintage", 28),
    _foot("rangers football shirt vintage", 28),
    _foot("italy football shirt 90s", 28),
    _foot("brazil football shirt 90s", 30),

    # ----- [CAM] cameras only (accessories blocked, untested = resell x0.7) -----
    _cam("canon ixus 70", 35),
    _cam("canon ixus 80", 35),
    _cam("canon ixus 75", 30),
    _cam("canon ixus 85", 30),
    _cam("canon ixus 100", 30),
    _cam("canon ixus 860", 28),
    _cam("canon ixus 870", 30),
    _cam("canon ixus 960", 32),
    _cam("canon powershot g10", 45),
    _cam("canon powershot g11", 50),
    _cam("canon powershot s95", 45),
    _cam("canon powershot s90", 38),
    _cam("canon ixus", 25, items=30),
    _cam("canon powershot", 25, items=30),
    _cam("sony cybershot dsc-w", 25, items=30),
    _cam("sony cybershot dsc-t", 28),
    _cam("sony cyber-shot", 25, items=30),
    _cam("sony rx100", 90),
    _cam("fujifilm finepix f31fd", 40),
    _cam("fujifilm finepix f200exr", 35),
    _cam("fujifilm finepix", 25, items=30),
    _cam("nikon coolpix", 25, items=30),
    _cam("olympus mju ii", 65),
    _cam("olympus mju", 35),
    _cam("olympus stylus", 35),
    _cam("olympus trip 35", 55),
    _cam("panasonic lumix lx3", 55),
    _cam("panasonic lumix lx5", 55),
    _cam("panasonic lumix", 25, items=30),
    _cam("canon sure shot 35mm", 22),
    _cam("pentax espio", 22),
    _cam("35mm compact camera", 25, items=30),
    _cam("digicam", 25, items=30),

    # ----- [PATAGONIA] fleeces: Synchilla, Snap-T, Better Sweater, Retro-X -----
    _pat("patagonia synchilla", 36),
    _pat("patagonia lightweight synchilla", 32),
    _pat("patagonia snap t", 40),
    _pat("patagonia better sweater", 36),
    _pat("patagonia retro x", 50),
    _pat("patagonia retro pile", 45),
    _pat("patagonia fleece jacket", 32, items=30),
    _pat("patagonia pullover fleece", 30, items=30),
    _pat("patagonia vintage fleece", 36),
    _pat("patagonia fleece", 30, items=30),

    # ----- [STONE/CP] Stone Island + C.P. Company (S M L XL, adults only) -----
    _stone("stone island", 45, items=30),
    _stone("stone island jumper", 50),
    _stone("stone island jacket", 70),
    _stone("stone island hoodie", 55),
    _stone("stone island sweatshirt", 55),
    _stone("stone island overshirt", 65),
    _stone("stone island polo", 35),
    _stone("stone island t shirt", 30),
    _stone("cp company", 40, items=30),
    _stone("c.p. company", 40, items=30),
    _stone("cp company sweatshirt", 45),
    _stone("cp company jumper", 40),
    _stone("cp company jacket", 60),
    _stone("cp company goggle jacket", 70),
    _stone("cp company overshirt", 55),

    # ----- [CONSOLE] consoles and handhelds (controllers: only the cheapest of the cheap) -----
    _console("nintendo ds lite", 40),
    _console("nintendo ds", 30, items=30),
    _console("nintendo 3ds", 65, items=30),
    _console("nintendo 3ds xl", 70),
    _console("nintendo 2ds", 45),
    _console("game boy", 40, items=30),
    _console("gameboy", 40, items=30),
    _console("game boy color", 45),
    _console("game boy advance", 45),
    _console("game boy advance sp", 60),
    _console("psp", 40, items=30),
    _console("psp go", 70),
    _console("ps vita", 85),
    _console("playstation vita", 85),
    _console("nintendo switch", 120, items=30),
    _console("nintendo switch lite", 90),
    _console("nintendo switch oled", 150),
    _console("playstation 4", 80, items=30),
    _console("playstation 4 pro", 110),
    _console("playstation 5", 250),
    _console("playstation 3", 45),
    _console("playstation 2", 40),
    _console("playstation", 40, items=30),
    _console("xbox one", 60),
    _console("xbox 360", 35),
    _console("xbox series s", 120),
    _console("xbox series x", 250),
    _console("xbox", 35, items=30),
    _console("console bundle", 50, items=30),
    _console("ps5 controller", 25),
    _console("xbox series x controller", 25),
    _console("dualsense controller", 25),
    _console("switch pro controller", 25),

    # ----- [VINTAGE TEE] HARLEY DAVIDSON + BAND TEES ONLY -----
    _tee("harley davidson t-shirt", 28),
    _tee("harley davidson tee", 28),
    _tee("vintage harley davidson t shirt", 30),
    _tee("harley davidson single stitch", 32),
    _tee("90s band tee", 35),
    _tee("vintage band tee", 35),
    _tee("vintage tour tee", 35),
    _tee("band t shirt single stitch", 35),
    _tee("nirvana t shirt vintage", 60),
    _tee("metallica t shirt vintage", 50),
    _tee("pink floyd t shirt vintage", 50),
    _tee("led zeppelin t shirt vintage", 50),
    _tee("rolling stones t shirt vintage", 50),
    _tee("wu tang t shirt vintage", 50),
    _tee("tupac t shirt vintage", 50),
    _tee("iron maiden t shirt vintage", 45),
    _tee("slayer t shirt vintage", 45),
    _tee("the cure t shirt vintage", 50),
    _tee("joy division t shirt", 50),
    _tee("ramones t shirt vintage", 45),

    # ===============================================================
    # SHOES. Each channel only shows NEW, LIKE NEW or VERY GOOD pairs.
    # ===============================================================

    # --- [NIKE] Nike + Jordan ONLY. UK sizes 8 to 11 ---
    _shoe("nike air force 1", 30),
    _shoe("nike air max 90", 38),
    _shoe("nike air max 95", 42),
    _shoe("nike air max 97", 42),
    _shoe("nike air max 98", 40),
    _shoe("nike air max plus", 42),
    _shoe("nike air max 1", 40),
    _shoe("nike air max 270", 35),
    _shoe("nike dunk low", 38),
    _shoe("air jordan 1 mid", 38),
    _shoe("nike react vision", 35),
    _shoe("nike react element 55", 40),
    _shoe("nike react infinity run", 35),
    _shoe("nike vapormax", 42),
    _shoe("nike huarache", 30),
    _shoe("nike cortez", 28),
    _shoe("nike vomero 5", 50),
    _shoe("nike shox", 50),
    _shoe("nike p-6000", 38),
    _shoe("nike blazer", 28),
    _shoe("nike air presto", 30),
    _shoe("nike react", 28, items=30),
    _shoe("nike air max", 28, items=30),

    # --- [NB] New Balance. UK men's 7 to 12 ---
    _nb("new balance 990", 60),
    _nb("new balance 990v3", 85),
    _nb("new balance 990v4", 75),
    _nb("new balance 991", 65),
    _nb("new balance 992", 70),
    _nb("new balance 993", 65),
    _nb("new balance 2002r", 55),
    _nb("new balance 1906r", 55),
    _nb("new balance 550", 42),
    _nb("new balance 9060", 55),
    _nb("new balance 327", 32),
    _nb("new balance 530", 30),
    _nb("new balance 996", 32),
    _nb("new balance 998", 60),
    _nb("new balance 576", 55),
    _nb("new balance made in usa", 28, items=30),
    _nb("new balance made in england", 28, items=30),
    _nb("new balance trainers", 28, items=30),

    # --- [ADIDAS] UK men's 7 to 12 ---
    _adi("adidas samba", 38),
    _adi("adidas spezial", 45),
    _adi("adidas handball spezial", 45),
    _adi("adidas gazelle", 35),
    _adi("adidas sl72", 38),
    _adi("adidas campus 00s", 35),
    _adi("adidas tobacco", 40),
    _adi("adidas predator", 35),
]

# ---------------------------------------------------------------
# MISSPELLING HUNTER
# (category, misspellings, [(product word, size kind, resell, optional extras)])
# The listing TITLE must contain the misspelling to count.
# ---------------------------------------------------------------
MISSPELL_PLAN = [
    ("carhartt", ["carhart", "carharrt", "carhatt"],
     [("jacket", "tops", 30),
      ("jeans", "bottoms", 15, {"alert_under": 8, "no_modern": True})]),
    ("dickies", ["dickie", "dickeys"],
     [("jacket", "tops", 27)]),
    ("ralph_lauren", ["ralf lauren", "ralph laren", "ralph lauran"],
     [("jumper", "tops", 14, {"require_any": RL_TYPE_WORDS})]),
    ("patagonia", ["patagonai", "patagona", "patogonia"],
     [("fleece", "tops", 36, {"min_buy": 8, "require_any": PATAGONIA_WORDS})]),
    ("cameras", ["cannon"],
     [("ixus", None, 25, {"min_buy": 8, "require_any": CAMERA_WORDS}),
      ("powershot", None, 25, {"min_buy": 8, "require_any": CAMERA_WORDS})]),
    ("mertra_tnf", ["northface", "tnf"],
     [("puffer", "tops", 32, {"alert_under": 16, "require_any": NF_PUFFER_WORDS})]),
    ("mertra_tnf", ["mertrra", "meertra"],
     [("puffer", None, 60, {"alert_under": 42, "ping_under": 38, "items": 30,
                            "require_any": MERTRA_PUFFER_WORDS})]),
]


def _misspelled_targets():
    out = []
    for channel, spellings, products in MISSPELL_PLAN:
        for sp in spellings:
            for prod in products:
                word, kind, resell = prod[0], prod[1], prod[2]
                extras = dict(prod[3]) if len(prod) > 3 else {}
                out.append(_t(sp + " " + word, resell, channel, kind,
                              must_match=[sp], misspelled=True, **extras))
    return out


TARGETS = TARGETS + _misspelled_targets()
