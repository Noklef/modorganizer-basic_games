import mobase

from PyQt6.QtCore import QFileInfo
from ..basic_game import BasicGame


class GrandTheftAutoIVModDataChecker(mobase.ModDataChecker):
    def __init__(self):
        super().__init__()
        # FusionFix mapping for GTAIV/update/
        self._update_dir_names = {
            "common",
            "pc",
            "tbogt",
            "tlad",
            "various fixes",
        }
        # root level mappings for GTAIV/
        self._root_dir_names = {"update", "plugins"}

    def _loose_update_dirs(
        self, filetree: mobase.IFileTree
    ) -> list[mobase.FileTreeEntry]:
        loose_dirs: list[mobase.FileTreeEntry] = []
        for entry in filetree:
            if entry.isDir() and entry.name().casefold() in self._update_dir_names:
                loose_dirs.append(entry)
        return loose_dirs

    def dataLooksValid(
        self, filetree: mobase.IFileTree
    ) -> mobase.ModDataChecker.CheckReturn:
        if self._loose_update_dirs(filetree):
            return mobase.ModDataChecker.FIXABLE

        # Relative folders to the GTAIV/ root
        has_root_dir = any(
            entry.isDir() and entry.name().casefold() in self._root_dir_names
            for entry in filetree
        )
        if has_root_dir:
            return mobase.ModDataChecker.VALID
        return mobase.ModDataChecker.INVALID

    def fix(self, filetree: mobase.IFileTree) -> mobase.IFileTree:
        for entry in self._loose_update_dirs(filetree):
            filetree.move(entry, "update/", policy=mobase.IFileTree.MERGE)
        return filetree


class GrandTheftAutoIVGame(BasicGame):
    Name = "Grand Theft Auto IV"
    Author = "Noklef"
    Version = "1.0"

    GameName = "Grand Theft Auto IV: The Complete Edition"
    GameShortName = "gta4"
    GameNexusName = "gta4"
    GameSteamId = 12210

    # Save game data location for Complete Edition
    # \<user-id>\ apprended at the end 
    GameSavesDirectory = "%USERPROFILE%/Documents/Rockstar Games/GTA IV/Profiles"
    GameBinary = "GTAIV/GTAIV.exe"
    GameDataPath = "GTAIV"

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
