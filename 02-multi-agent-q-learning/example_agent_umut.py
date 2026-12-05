import random
import foraging

NORTH = 0
SOUTH = 1
WEST = 2
EAST = 3

ACTIONS = [NORTH, SOUTH, WEST, EAST]


class ExampleAgent:
    def __init__(self, w, h, a):
        self.width = w
        self.height = h
        self.agents = a

        self.alpha = 0.3
        self.gamma = 0.95
        self.epsilon = 0.2
        self.epsilon_min = 0.05
        self.epsilon_decay = 0.999

        self.Q = {}

        self.last_states = None
        self.last_actions = None
        self.last_reward = 0.0

    def _get_objects(self, world_map):
        objs = []
        for i, row in enumerate(world_map):
            for j, val in enumerate(row):
                if val > 0:
                    objs.append((i, j, val))
        return objs

    def _local_state(self, world_map, agent_pos):
        ax, ay = agent_pos
        objects = self._get_objects(world_map)
        if not objects:
            return (0, 0)

        min_obj = None
        min_dist = None
        for ox, oy, lvl in objects:
            d = abs(ox - ax) + abs(oy - ay)
            if (min_dist is None) or (d < min_dist):
                min_dist = d
                min_obj = (ox, oy)

        ox, oy = min_obj
        dx = ox - ax
        dy = oy - ay

        def sign(v):
            if v < 0:
                return -1
            elif v > 0:
                return 1
            return 0

        return (sign(dx), sign(dy))

    def _get_Q_row(self, state):
        if state not in self.Q:
            self.Q[state] = [0.0, 0.0, 0.0, 0.0]
        return self.Q[state]

    def _select_action(self, state):
        q_row = self._get_Q_row(state)
        if random.random() < self.epsilon:
            return random.choice(ACTIONS)
        max_q = max(q_row)
        best_actions = [a for a, q in enumerate(q_row) if q == max_q]
        return random.choice(best_actions)

    def action(self, state):
        world_map, agent_locations = state

        if self.last_states is not None and self.last_actions is not None:
            next_states = [
                self._local_state(world_map, loc) for loc in agent_locations
            ]
            for s, a, s_next in zip(self.last_states, self.last_actions, next_states):
                q_row = self._get_Q_row(s)
                next_row = self._get_Q_row(s_next)
                td_target = self.last_reward + self.gamma * max(next_row)
                td_error = td_target - q_row[a]
                q_row[a] += self.alpha * td_error

        current_states = [
            self._local_state(world_map, loc) for loc in agent_locations
        ]
        actions = []
        for s in current_states:
            a = self._select_action(s)
            actions.append(a)

        self.last_states = current_states
        self.last_actions = actions

        if self.epsilon > self.epsilon_min:
            self.epsilon *= self.epsilon_decay

        return actions

    def reward(self, reward):
        self.last_reward = reward


if __name__ == '__main__':
        WIDTH = 5
        HEIGHT = 5
        OBJECTS = 10
        AGENTS = 5

        env = foraging.ForagingEnvironment(WIDTH, HEIGHT, OBJECTS, AGENTS)
        agent = ExampleAgent(WIDTH, HEIGHT, AGENTS)

        for episode in range(5):
            state = env.reset()
            agent.last_states = None
            agent.last_actions = None
            agent.last_reward = 0.0

            R = 0
            while not env.done():
                reward, *state = env.perform_actions(agent.action(state))
                agent.reward(reward)
                R += reward
            print(f'Finished with reward: {R:.2f}')

        env.render_history()
