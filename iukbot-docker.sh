# OUTPUTS SCAN DATA TO ~/.iukbot/scans

docker run --rm -it -v "$HOME/.iukbot/scans:/root/.iukbot/scans" -v "$HOME/.config/iukbot:/root/.config/iukbot" iukbot:stable "$@"
