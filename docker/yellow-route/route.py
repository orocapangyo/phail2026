"""The three public instruction variants of the DROID yellow-on-red task."""
TARGET = {
    'stack the yellow block on the red block',
    'stack blocks: yellow on red',
    'pick up the yellow block on the left and place it precisely on top of the red block in front of the birdhouse',
}


def use_pi(task):
    return ' '.join(task.lower().split()).rstrip('.') in TARGET
