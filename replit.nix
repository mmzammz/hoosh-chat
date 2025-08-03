{ pkgs }: {
  deps = [
    pkgs.python310
    pkgs.python310Packages.flask
    pkgs.python310Packages.deep-translator
    pkgs.python310Packages.requests
  ];
}