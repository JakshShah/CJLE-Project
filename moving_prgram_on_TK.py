import tkinter as tk

CHARACTER_SIZE = 20
MOVEMENT_STEP = 10

class CharacterGame:
    def __init__(self,root):
        self.root = root
        self.root.title("Arrow Key Movement")
        
        self.canvas = tk.Canvas = tk.Canvas(root, width=400, height=400, bg="white")
        self.canvas.pack()
        
        self.character = self.canvas.creat_rectangle(190, 190, 190 + CHARACTER_SIZE, 190 + CHARACTER_SIZE, fill_C="blue")
        
        self.canvas.bind("<Left>", self.move_left)
        self.canvas.bind("<Right>", self.move_right)
        self.canvas.bind("<Up>", self.move_up)
        self.canvas.bind("<Down>", self.move_down)
        
        self.canvas.focus_set()
        
    def move_left(self, event):
        self.canvas.move(self.character,-MOVEMENT_STEP,0)
        
    def move_right(self, event):
        self.canvas.move(self.character,MOVEMENT_STEP,0)
        
    def move_up(self, event):
        self.canvas.move(self.character,0,-MOVEMENT_STEP)
        
    def move_down(self, event):
        self.canvas.move(self.character,0,MOVEMENT_STEP)
        
if __name__ == "__main__":
    root = tk.Tk()
    game = CharacterGame(root)
    root.mainloop()
        
        
        
    
        
        