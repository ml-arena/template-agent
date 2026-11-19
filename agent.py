"""A random-action agent for a Gymnasium challenge (e.g. LunarLander).

The platform creates one `Agent()` with no argument, calls
`setup(observation_space, action_space)` once, then `choose_action(...)` on
every step. Each challenge page shows the agent template of that challenge:
start from it if the methods differ.
"""
import numpy as np

from flexkit.spaces import decode_space  # provided by the platform's runtime images


class Agent:
    def __init__(self):
        self.observation_space = None
        self.action_space = None
        self._rng = np.random.default_rng(0)

    def setup(self, observation_space, action_space):
        self.observation_space = decode_space(observation_space)
        self.action_space = decode_space(action_space)
        return True

    def choose_action(self, observation, reward=0.0, terminated=False,
                      truncated=False, info=None, action_mask=None):
        if terminated or truncated:
            return None
        return int(self.action_space.sample())  # replace with your policy
