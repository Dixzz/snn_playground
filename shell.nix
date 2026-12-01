
{ pkgs ? import <nixpkgs> {} }:

pkgs.mkShell {
  packages = with pkgs; [
    python312
    uv
  ];

  LD_LIBRARY_PATH = pkgs.lib.makeLibraryPath [
    pkgs.stdenv.cc.cc.lib   # provides libstdc++.so.6
    pkgs.zlib               # often needed too (numpy, etc.)
  ];

  shellHook = ''
    # Create virtual environment if it doesn't exist
    if [ ! -d .venv ]; then
      uv venv --python ${pkgs.python312}/bin/python .venv
    fi

    # Activate virtual environment
    source ./.venv/bin/activate

    # Install requirements
    if [ -f req.txt ]; then
      echo "Installing Python requirements..."
      uv pip install -r req.txt
    else
      echo "Warning: req.txt not found!"
    fi

    echo "Python virtual environment activated!"
    echo "Python: $(which python)"
  '';
}
