# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['app.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('image/traffic_car.jpg', 'image'),
        ('image/traffic_pedestrian.jpg', 'image'),
        ('image/traffic_reversible.jpg', 'image'),
        ('image/cross_regulated.jpg', 'image'),
        ('image/cross_unregulated.jpg', 'image'),
        ('image/cross_round.jpg', 'image'),
        ('image/cross_t.jpg', 'image'),
        ('image/sign_crosswalk.jpg', 'image'),
        ('image/sign_children.jpg', 'image'),
        ('image/sign_no_pedestrians.jpg', 'image'),
        ('image/sign_no_stopping.jpg', 'image'),
        ('image/sign_main_road.jpg', 'image'),
        ('image/welcome.jpg', 'image'),
    ],
    hiddenimports=[
        'PIL',
        'PIL._tkinter_finder',
        'tkinter',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='Перекресток',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='Перекресток',
)