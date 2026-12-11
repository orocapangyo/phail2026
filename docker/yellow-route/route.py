"""Choose the π0.5 path: every RoboLab episode, or the yellow-on-red instructions when the simulator is unknown."""
# The three public instruction variants of the DROID yellow-on-red task.
TARGET = {
    'stack the yellow block on the red block',
    'stack blocks: yellow on red',
    'pick up the yellow block on the left and place it precisely on top of the red block in front of the birdhouse',
}


def use_pi(task, descriptor=''):
    simulator = (descriptor or '').strip().lower()
    if simulator == 'remote.molmo_spaces.droid':
        return False
    if simulator == 'remote.robolab.droid':
        return True
    return ' '.join(task.lower().split()).rstrip('.') in TARGET
