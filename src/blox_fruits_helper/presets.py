"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Race Notes': 'Race Notes for Blox Fruits.',
    'Fruit List': 'Preset Fruit List on the Blox Fruits page.',
    'Sword Checklist': 'Sword Checklist for Blox Fruits.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# page-2pfu-ba36dd
