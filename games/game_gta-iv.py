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

    def _contains_valid_dirs(self, filetree: mobase.IFileTree) -> bool:
        for entry in filetree:
            if not entry.isDir():
                continue
            if entry.name().casefold() in self._valid_dir_names:
                return True
        return False

    def _find_update_dir(self, filetree: mobase.IFileTree) -> mobase.IFileTree | None:
        for entry in filetree:
            if entry.isDir() and entry.name().casefold() == "update":
                return entry
        if len(filetree) == 1 and filetree[0].isDir():
            return self._find_update_dir(filetree[0])
        return None

    def dataLooksValid(
        self, filetree: mobase.IFileTree
    ) -> mobase.ModDataChecker.CheckReturn:
        if self._contains_valid_dirs(filetree):
            return mobase.ModDataChecker.VALID

        update_dir = self._find_update_dir(filetree)
        if update_dir is not None and self._contains_valid_dirs(update_dir):
            return mobase.ModDataChecker.FIXABLE
        return mobase.ModDataChecker.INVALID

    def fix(self, filetree: mobase.IFileTree) -> mobase.IFileTree:
        update_dir = self._find_update_dir(filetree)
        if update_dir is not None:
            filetree.merge(update_dir)
            update_dir.detach()
        return filetree


class GrandTheftAutoIVGame(BasicGame):
    Name = "Grand Theft Auto IV"
    Author = "Noklef"
    Version = "1.0"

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

    def iniFiles(self):
        # NOTE: this breaks if you have per-profile ini files enabled
        ini = self.gameDirectory().absoluteFilePath("GTAIV/plugins/GTAIV.EFLC.FusionFix.ini")
        if QFileInfo(ini).exists():
            return [ini]
        return []

    def executables(self):
        return [
            mobase.ExecutableInfo(
                "Grand Theft Auto IV",
                QFileInfo(self.gameDirectory().absoluteFilePath(self.binaryName())),
            )
        ]
