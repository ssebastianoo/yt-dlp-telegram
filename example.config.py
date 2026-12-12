# The telegram bot token
token: str = "123456789:ABcdefGhiJKlmnO"

# The donation link shown by /donate
donation_url: str = "https://ko-fi.com/ssebastianoo"

# A list of user ids that are allowed to use the bot, if None everyone is allowed
whitelist: list[int] | None = None  # Example: [123456789, 987654321]

# A list of user ids that are not allowed to use the bot, if None everyone is allowed
blacklist: list[int] | None = None

# The logs channel id, if none set to None
logs: int | None = None

# The maximum file size in bytes
max_filesize: int = 50000000

# The maximum cookie file size in bytes (default 1MB)
max_cookie_filesize: int = 1000000

# Maximum number of concurrent downloads allowed per user
max_user_concurrent_downloads: int = 1

# Maximum number of concurrent downloads allowed globally (shared across all users)
max_global_concurrent_downloads: int = 2

# How many times to retry a download on transient errors (rate limiting, network timeouts)
max_retries: int = 3

# Seconds to wait between retry attempts
retry_delay: int = 5

# The output folder for downloaded files, it gets cleared after each download
output_folder: str = "/tmp/satoru"

# The allowed domains for downloading videos
allowed_domains: list[str] = [
    "youtube.com",
    "www.youtube.com",
    "youtu.be",
    "m.youtube.com",
    "youtube-nocookie.com",
    "tiktok.com",
    "www.tiktok.com",
    "vm.tiktok.com",
    "vt.tiktok.com",
    "tt.site",
    "www.tt.site",
    "instagram.com",
    "www.instagram.com",
    "twitter.com",
    "www.twitter.com",
    "x.com",
    "www.x.com",
    "bsky.app",
    "www.bsky.app",
    "twitch.tv",
    "www.twitch.tv",
    "m.twitch.tv"
]

# The allowed domains for downloading images via gallery-dl.
# If None, all domains are allowed.
allowed_image_domains: list[str] | None = None

# secret key used to encrypt/decrypt stores cookies
secret_key: str = "your-secret-key"

# this is used to solve youtube challenges, you can set it to None if you don't
# need it or change the runtime like {"bun": {"path": "bun"}}
js_runtime: dict[str, dict[str, str] | None] | None = {"node": {"path": "node"}}

# Channel to forward videos to when using the /forward command or when
# authorized users send links in private chat. Set to None to disable.
forward_to: int | None = None

# User IDs allowed to forward videos (used when forward_to is set)
forward_permissions: list[int] = []
