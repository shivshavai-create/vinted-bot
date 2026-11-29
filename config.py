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
        "chaps", "lauren ralph
