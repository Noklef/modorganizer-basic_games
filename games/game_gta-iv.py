import mobase

from PyQt6.QtCore import QFileInfo
from ..basic_game import BasicGame


class GrandTheftAutoIVModDataChecker(mobase.ModDataChecker):
    def __init__(self):
        super().__init__()
        self._valid_dir_names = {
            "common",
            "pc",
            "tbogt",
            "tlad",
            "various fixes",
        }

    def dataLooksValid(
        self, filetree: mobase.IFileTree
    ) -> mobase.ModDataChecker.CheckReturn:
        parent = filetree.parent()
        if parent is not None and self.dataLooksValid(parent) is self.FIXABLE:
            return self.FIXABLE

        has_update_folder = False
        for entry in filetree:
            if not entry.isDir():
                continue
            name = entry.name().casefold()
            if name in self._valid_dir_names:
                return mobase.ModDataChecker.VALID
            if name == "update":
                has_update_folder = True

        if has_update_folder:
            return mobase.ModDataChecker.FIXABLE

        return mobase.ModDataChecker.INVALID

    def fix(self, filetree: mobase.IFileTree) -> mobase.IFileTree:
        update_dir = None
        for entry in filetree:
            if entry.isDir() and entry.name().casefold() == "update":
                update_dir = entry
                break

        if update_dir is not None:
            filetree.merge(update_dir)
            update_dir.detach()

        return filetree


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

    def init(self, organizer: mobase.IOrganizer) -> bool:
        super().init(organizer)
        self._register_feature(GrandTheftAutoIVModDataChecker())
        return True

    def executables(self):
        return [
            mobase.ExecutableInfo(
                "Grand Theft Auto IV",
                QFileInfo(self.gameDirectory().absoluteFilePath(self.binaryName())),
            )
        ]
