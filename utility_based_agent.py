class UtilityBasedAgent:

    def utility_function(self, route):
        # Higher is better; time, battery and risk are penalties
        return round(100
                     - 2 * route["time_min"]
                     - 0.5 * route["battery_used"]
                     - 80 * route["risk"], 2)

    def best_route(self, routes):
        best_route = None
        best_score = float('-inf')

        for name, route in routes.items():
            score = self.utility_function(route)
            print(f' {name}: time_min={route["time_min"]}, '
                  f'battery_used={route["battery_used"]}, '
                  f'risk={route["risk"]} -> Utility = {score}')

            if score > best_score:
                best_score = score
                best_route = name

        return best_route, best_score


routes = {
    'R1': {'time_min': 18, 'battery_used': 35, 'risk': 0.10},
    'R2': {'time_min': 12, 'battery_used': 55, 'risk': 0.30},
    'R3': {'time_min': 25, 'battery_used': 20, 'risk': 0.05},
    'R4': {'time_min': 15, 'battery_used': 40, 'risk': 0.20},
}

agent = UtilityBasedAgent()
print(agent.best_route(routes))