#======== goal based agent ===========

class GBA:
    def __init__(self, goal):
        self.goal = goal
        
    def sense(self, current_pos):
        return current_pos
        
    def decide(self, percept):
        row, column = percept
        goal_row, goal_column = self.goal
        
        if row < goal_row:          return "Move right"
        elif column < goal_column:  return "Move down"
        elif row > goal_row:        return "Move left"
        elif column > goal_column:  return "Move up"
        else:                       return "GOAL"
        
    def act(self, action, position):
        row, column = position
        
        if action == "Move right":  row+=1
        elif action == "Move left": row-=1
        elif action == "Move up":   column-=1
        elif action == "Move down": column+=1
        
        return row, column
    

    
    def run(self, start):
        starting_pos = start
        
        while True:
            
            percept = self.sense(starting_pos)
            
            action = self.decide(percept)
            
            print(f"Position: {starting_pos} -> Action: {action}")
            
            if action == "GOAL":
                break
            
            starting_pos = self.act(action, starting_pos)
            
        
    

agent = GBA(goal=(2, 2))
agent.run(start=(0, 0))
























