from enum import Enum, StrEnum, auto

APPLICATION_NAME = "MarkerMatic"
APPLICATION_NAME_LEGACY = "Digico-Reaper Link"
APPLICATION_AUTHOR = "Justin Stasiw"
APPLICATION_DESCRIPTION = (
    "A tool to automate cueing and marker placement between consoles and DAWs"
)
APPLICATION_COPYRIGHT = "© 2026 Justin Stasiw and Liam Steckler"
BUNDLE_IDENTIFIER = "com.justinstasiw.markermatic"
CONFIG_FILENAME = "settings.ini"
CONFIG_FILENAME_LEGACY = "settingsV3.ini"
ICON_MAC_FILENAME = "markermaticicon.icns"
ICON_WIN_FILENAME = "markermaticicon.ico"
LOG_FILENAME = "MarkerMatic.log"
VERSION = "4.5.2 (Build 1048)"
VERSION_EXTRA = "4.5.2.1048"
VERSION_SHORT = "4.5.2"
WEBSITE = "https://markermatic.com"
WEBSITE_DOCUMENTATION = "https://markermatic.com/docs"
WEBSITE_LICENSE = "https://markermatic.com/license"

CONNECTION_RECONNECTION_DELAY_SECONDS = 5
CONNECTION_TIMEOUT_SECONDS = 2
MESSAGE_TIMEOUT_SECONDS = 5
HIGHEST_THREAD_TIMEOUT = max(
    CONNECTION_RECONNECTION_DELAY_SECONDS,
    CONNECTION_TIMEOUT_SECONDS,
    MESSAGE_TIMEOUT_SECONDS,
)
THREAD_JOIN_TIMEOUT = HIGHEST_THREAD_TIMEOUT * 2

CHECK_CONNECTION_TIME = 10
CHECK_CONNECTION_TIMEOUT = 2
CHECK_CONNECTION_TIME_COMBINED = CHECK_CONNECTION_TIME + CHECK_CONNECTION_TIMEOUT

IP_LISTEN_ANY = ""
IP_LOOPBACK = "127.0.0.1"
IP_OUTBOUND_ANY = "0.0.0.0"

MAX_IP_LENGTH = 45

MIDI_PORT_NONE = "None"

# (Default) Network Ports
PORT_EXTERNAL_CONTROL_RECEIVE = 49103
PORT_REAPER_RECEIVE = 49101
PORT_REAPER_SEND = 49102
PORT_STUDER_EMBER_RECEIVE = 49104

WXPYTHON_USE_NATIVE_BUTTONS = False

SPARKLE_BASE_URL = "https://markermatic.com/updates"
SPARKLE_MAC_ARM64_URL = f"{SPARKLE_BASE_URL}/macos-arm64-appcast.xml"
SPARKLE_MAC_X64_URL = f"{SPARKLE_BASE_URL}/macos-x64-appcast.xml"
SPARKLE_WIN_X64_URL = f"{SPARKLE_BASE_URL}/win-x64-appcast.xml"

SPARKLE_PUBLIC_ED_KEY = "Y6lCSD9GlDM0vOV2ZVVhNE1P9C4WDOPQeM0qzhuIRew="


class ApplicationMode:
    def __init__(self, osc: str, ui: str) -> None:
        self.osc = osc
        self.ui = ui

    def __str__(self) -> str:
        return self.ui


class PlaybackState(Enum):
    RECORDING = ApplicationMode("recording", "Recording")
    PLAYBACK_TRACK = ApplicationMode("playback-track", "Playback Tracking")
    PLAYBACK_NO_TRACK = ApplicationMode("playback-no-track", "Playback No Track")

    def __str__(self) -> str:
        return self.value.osc

    @property
    def ui(self) -> str:
        return self.value.ui


class TransportAction(StrEnum):
    PLAY = "play"
    STOP = "stop"
    RECORD = "record"


class ArmedAction(StrEnum):
    ARM_ALL = "arm_all"
    DISARM_ALL = "disarm_all"


class PyPubSubTopics(StrEnum):
    REQUEST_DAW_RESTART = auto()
    UPDATE_MAIN_WINDOW_DISPLAY_SETTINGS = auto()
    SHUTDOWN_SERVERS = auto()
    HANDLE_CUE_LOAD = auto()
    CONSOLE_CONNECTED = auto()
    CONSOLE_DISCONNECTED = auto()
    CHANGE_PLAYBACK_STATE = auto()
    PLACE_MARKER_WITH_NAME = auto()
    DAW_CONNECTION_STATUS = auto()
    TRANSPORT_ACTION = auto()
    ARMED_ACTION = auto()
    IS_ME = auto()
