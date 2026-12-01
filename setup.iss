; Inno Setup Script for Franchetti Raw Converter Pro v2.59.0
; Build: iscc setup.iss
; Output: Output/Franchetti_Raw_Converter_Setup_v2.59.0.exe

#define AppName "Franchetti Raw Converter Pro"
#define AppVersion "2.59.0"
#define AppVersionTuple "2.59.0.0"
#define AppPublisher "Franchetti"
#define AppWebsite "https://github.com/FranchettiBiagio/raw-converter-pro"
#define AppExeName "FranchettiRawConverterPro.exe"
#define SourceExe "dist\FranchettiRawConverterPro.exe"
#define OutputBaseName "Franchetti_Raw_Converter_Setup_v2.59.0"

[Setup]
AppId={{A1B2C3D4-E5F6-7890-ABCD-EF1234567890}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher={#AppPublisher}
AppPublisherURL={#AppWebsite}
AppSupportURL={#AppWebsite}
AppUpdatesURL={#AppWebsite}/releases
DefaultDirName={autopf}\{#AppName}
DefaultGroupName={#AppName}
AllowNoIcons=yes
OutputDir=Output
OutputBaseFilename={#OutputBaseName}
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
ArchitecturesInstallIn64BitMode=x64compatible
ArchitecturesAllowed=x64compatible
PrivilegesRequired=lowest
UsePreviousAppDir=no
UsePreviousGroup=no
UsePreviousLanguage=no
CreateAppDir=yes
DisableDirPage=yes
DisableProgramGroupPage=yes
DisableReadyPage=yes
DisableFinishedPage=yes
ShowLanguageDialog=auto
LicenseFile=LICENSE
SetupIconFile=icon.ico
UninstallDisplayIcon={app}\{#AppExeName}
UninstallDisplayName={#AppName} {#AppVersion}
UninstallDisplaySize=82000000
UninstallFilesDir={app}

; Firma Authenticode: attiva solo compilando con /DSIGN.
; tools\sign_and_build.ps1 genera sign_tool.iss con il comando signtool
; corretto (certificato, timestamp, eventuale dlib Azure) e poi compila
; con  ISCC /DSIGN setup.iss
; Senza /DSIGN il build resta identico a prima (nessuna firma).
#ifdef SIGN
#include "sign_tool.iss"
SignTool=frctool
SignedUninstaller=yes
#endif

[Languages]
Name: "italian"; MessagesFile: "compiler:Languages\Italian.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"

[CustomMessages]
italian.AppComment=Convertitore RAW professionale con pipeline Y/Cb/Cr e denoise ISO
english.AppComment=Professional RAW converter with Y/Cb/Cr pipeline and ISO denoise
italian.GuideComment=Guida elementare a tutte le funzioni e impostazioni consigliate
english.GuideComment=Plain-language guide to every feature and recommended settings
italian.ShortComment=Convertitore RAW professionale
english.ShortComment=Professional RAW converter
italian.GuideShortcut=Guida completa
english.GuideShortcut=Complete guide
italian.Win10Required=Franchetti Raw Converter Pro richiede Windows 10 o superiore.%nAggiorna Windows per installare il programma.
english.Win10Required=Franchetti Raw Converter Pro requires Windows 10 or later.%nPlease update Windows before installing.

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
Source: "{#SourceExe}"; DestDir: "{app}"; Flags: ignoreversion
Source: "README.md"; DestDir: "{app}"; Flags: ignoreversion isreadme
Source: "README.en.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "LICENSE"; DestDir: "{app}"; Flags: ignoreversion
Source: "PRIVACY.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "CHANGELOG.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "USER_MANUAL.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "GUIDA_COMPLETA.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "GUIDA_COMPLETA.html"; DestDir: "{app}"; Flags: ignoreversion
Source: "FAQ.md"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\{#AppName}"; Filename: "{app}\{#AppExeName}"; WorkingDir: "{app}"; Comment: "{cm:AppComment}"
Name: "{group}\{cm:GuideShortcut}"; Filename: "{app}\GUIDA_COMPLETA.html"; WorkingDir: "{app}"; Comment: "{cm:GuideComment}"
Name: "{group}\{cm:UninstallProgram,{#AppName}}"; Filename: "{uninstallexe}"; WorkingDir: "{app}"
Name: "{userdesktop}\{#AppName}"; Filename: "{app}\{#AppExeName}"; WorkingDir: "{app}"; Comment: "{cm:ShortComment}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#AppExeName}"; Description: "{cm:LaunchProgram,{#StringChange(AppName, '&', '&&')}}"; Flags: nowait postinstall skipifsilent

[UninstallDelete]
Type: filesandordirs; Name: "{app}"

[UninstallRun]
; Nessuna traccia nel registro o in Program Files. L'unico dato che resta è
; la lingua scelta dall'utente in %APPDATA%\FranchettiRawConverterPro:
; è una preferenza, non una configurazione, e sopravvive alla reinstallazione.

[Code]
function InitializeSetup(): Boolean;
begin
  // Richiede Windows 10 o superiore ($0A000000 = 10.0.0)
  if GetWindowsVersion < $0A000000 then
  begin
    MsgBox(ExpandConstant('{cm:Win10Required}'), mbError, MB_OK);
    Result := False;
  end
  else
    Result := True;
end;
