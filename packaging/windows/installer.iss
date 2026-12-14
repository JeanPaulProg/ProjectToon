; Inno Setup recipe: turns dist\toon-player\ into one installer.
; Build with: iscc /DAppVersion=1.0.0 packaging\windows\installer.iss

#ifndef AppVersion
  #error Pass the version with /DAppVersion=x.y.z
#endif

[Setup]
; Identifies the app between versions: never change it
AppId={{8C0B8E52-6D0B-4B0E-9A57-2F6E3D1C7A94}
AppName=Toon Player
AppVersion={#AppVersion}
; Installs for the current user only, so it does not ask for an administrator
PrivilegesRequired=lowest
DefaultDirName={autopf}\Toon Player
DisableProgramGroupPage=yes
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
SetupIconFile=toon-player.ico
UninstallDisplayIcon={app}\toon-player.exe
OutputDir=..\..\dist
OutputBaseFilename=ToonPlayer-{#AppVersion}-setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Languages]
Name: "en"; MessagesFile: "compiler:Default.isl"
Name: "es"; MessagesFile: "compiler:Languages\Spanish.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; Flags: unchecked

[InstallDelete]
; An update must not leave files of the previous version behind
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "..\..\dist\toon-player\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\Toon Player"; Filename: "{app}\toon-player.exe"
Name: "{autodesktop}\Toon Player"; Filename: "{app}\toon-player.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\toon-player.exe"; Description: "{cm:LaunchProgram,Toon Player}"; Flags: nowait postinstall skipifsilent
