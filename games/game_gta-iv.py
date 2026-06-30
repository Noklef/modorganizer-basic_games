import mobase

from PyQt6.QtCore import QFileInfo
from ..basic_game import BasicGame


class GrandTheftAutoIVGame(BasicGame):
    Name = "Grand Theft Auto IV"
    Author = "Noklef"
    Version = "0.1"

    GameName = "Grand Theft Auto IV: The Complete Edition"
    GameShortName = "gta4"
    GameNexusName = "gta4"
    GameSteamId = 12210

    GameBinary = "GTAIV/GTAIV.exe"

    # GTA IV INI Location (encrypted though)
    #GameIniFiles = "%LOCALAPPDATA%\Rockstar Games\GTA IV\Settings\SETTINGS.CFG"

    # Save game data location for Complete Edition
    # \<user-id>\ apprended at the end 
    GameSavesDirectory = "%USERPROFILE%/Documents/Rockstar Games/GTA IV/Profiles"

    # NOTE: Mods installed for FusionFix are stored within `/update` folder
    # Assumption that mods will always be FusionFix (TODO: look into non-FusionFix mod loading)
    GameDataPath = "GTAIV/update"

    def executables(self):
        return [
            mobase.ExecutableInfo(
                "Grand Theft Auto IV",
                QFileInfo(self.gameDirectory().absoluteFilePath(self.binaryName())),
            )
        ]
