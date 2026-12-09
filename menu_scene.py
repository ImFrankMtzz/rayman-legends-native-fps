import hashlib
import re
import struct
import zlib

SCENE_PATH = 'cache/itf_cooked/pc/world/common/ui/menustart/pc/menustart_options.isc.ckd'
FPS_LABEL_ID = 45000
STOCK_SCENE_SHA256 = 'c3d24014f063fb7ccb208e4af528528bd77bb368a1d56a242f1af6a93d06c840'


def lookup_scene(bundle):
    filename = SCENE_PATH.split('/')[-1].encode()
    directory = SCENE_PATH.rsplit('/', 1)[0].encode() + b'/'
    bundle.seek(0)
    header = bundle.read(32)
    base = struct.unpack_from('>I', header, 12)[0]
    directory_bytes = bundle.read(base - 32)
    signature = directory + struct.pack('>I', len(filename)) + filename
    index = directory_bytes.index(signature)
    record = directory_bytes[index - 28:index]
    size, compressed = struct.unpack_from('>II', record)
    offset = struct.unpack_from('>Q', record, 16)[0]
    bundle.seek(base + offset)
    payload = bundle.read(compressed or size)
    scene = zlib.decompress(payload) if compressed else payload
    assert len(scene) == size
    return base, index + 4, record, scene


def packed_string(value):
    return struct.pack('>I', len(value)) + value


def move_and_rename(actor, old, new, down, across=0, parent_name=b'menuStart_options'):
    actor = bytearray(actor)
    assert actor[20:24 + len(old)] == packed_string(old)
    parent = actor.index(packed_string(parent_name))
    for at in (28 + len(old), parent + 8 + len(parent_name)):
        x, y = struct.unpack_from('>ff', actor, at)
        struct.pack_into('>ff', actor, at, x + across, y + down)
    return bytes(actor[:20]) + packed_string(new) + bytes(actor[24 + len(old):])


def replace_nav(actor, class_id, targets):
    pos = actor.index(bytes.fromhex(class_id)) + 12
    end = pos
    for _ in range(4):
        length = struct.unpack_from('>I', actor, end)[0]
        assert length < 64
        end += 4 + length
    return actor[:pos] + b''.join(map(packed_string, targets)) + actor[end:]


def add_fps_row(scene):
    if hashlib.sha256(scene).hexdigest() != STOCK_SCENE_SHA256:
        raise ValueError("This Options scene does not match the supported game archive")
    assert struct.unpack_from('>I', scene, 20)[0] == 58
    actor_slots = [m.start() for m in re.finditer(rb'\x97\xca\x62\x8b', scene)]
    assert len(actor_slots) == 58
    down = 28
    left = move_and_rename(scene[9037:9544], b'optionArrowLeft', b'optionFPSLeft', down)
    right = move_and_rename(scene[9544:10058], b'optionArrowRight', b'optionFPSRight', down)
    text = move_and_rename(scene[15543:16144], b'optionResolutionText', b'optionFPSText', down)
    label = move_and_rename(scene[10058:10408], b'uitextbox@10', b'optionFPSLabel', down,
                            parent_name=b'uibackground_splash@1')
    old_label = packed_string(b'Resolution') + struct.pack('>I', 0x18b0)
    assert label.count(old_label) == 1
    label = label.replace(old_label, packed_string(b'Frame Rate') + struct.pack('>I', FPS_LABEL_ID))
    left = replace_nav(left, 'ec59cf6e',
                       (b'optionControlLeft', b'optionFPSRight', b'optionArrowLeft', b'optionWindow'))
    right = replace_nav(right, 'ec59cf6e',
                        (b'optionFPSLeft', b'', b'optionArrowRight', b'optionWindow'))
    res_left = move_and_rename(scene[9037:9544], b'optionArrowLeft', b'optionArrowLeft', -19)
    res_right = move_and_rename(scene[9544:10058], b'optionArrowRight', b'optionArrowRight', -19)
    res_text = move_and_rename(scene[15543:16144], b'optionResolutionText', b'optionResolutionText', -19)
    res_label = move_and_rename(scene[10058:10408], b'uitextbox@10', b'uitextbox@10', -19,
                                parent_name=b'uibackground_splash@1')
    res_left = res_left.replace(packed_string(b'optionWindow'), packed_string(b'optionFPSLeft'), 1)
    res_right = res_right.replace(packed_string(b'optionWindow'), packed_string(b'optionFPSRight'), 1)
    win = move_and_rename(scene[26961:27271], b'optionWindow', b'optionWindow', 8)
    win = replace_nav(win, '4cefd4ba',
                      (b'optionControlLeft', b'optionControlLeft', b'optionFPSLeft', b'SFXVolumeSlider'))
    return (scene[:20] + struct.pack('>I', 62) + scene[24:9037] +
            left + right + text + label + res_left + res_right + res_label +
            scene[10408:15543] + res_text + scene[16144:26961] + win + scene[27271:])
