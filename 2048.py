from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import time
import random

def showHelp():
  help_text = """
  Move cells with
  arrows(Up, Left, Down, Right)
  to collect 2048.

  Author:
  Safichuk Danil
  frivermen@mail.ru
  """
  messagebox.showinfo("Help", help_text)

# setup new game
def newGame():
  global stopwatchStart, stopwatchRunning
  stopwatchStart = time.time() # to 0:00
  stopwatchRunning = True # start
  for r in range(4):
    for c in range(4):
      board[r][c] = '' # clear board
  newNumber()
  updateStopwatch()
  updateBoard()

def updateStopwatch():
  global stopwatchStart, stopwatchRunning
  if stopwatchRunning:
    elapsed = int(time.time() - stopwatchStart)
    minutes = elapsed // 60
    seconds = elapsed % 60
    stopwatchLabel.config(text=f"{minutes}:{seconds:02}")
    root.after(1000, updateStopwatch) # restart after 1 second

def keysHandle(event):
  if event.keysym == "Up":
    move("up")
  elif event.keysym == "Down":
    move("down")
  elif event.keysym == "Left":
    move("left")
  elif event.keysym == "Right":
    move("right")

def newNumber():
  empty_cells = []
  for r in range(4):
    for c in range(4):
      if board[r][c] == '':
        empty_cells.append((r, c))

  if not empty_cells:
    return

  row, col = random.choice(empty_cells)
  # generate 2 with 80% change, else generate 4
  board[row][col] = 2 if random.random() < 0.8 else 4

def compress(arr):
  numbers = []
  empty_count = 0

  for item in arr:
    if item == '':
      empty_count += 1 # skip
    else:
      numbers.append(item)
  
  merged = []
  i = 0
  while i < len(numbers):
    if i + 1 < len(numbers) and numbers[i] == numbers[i + 1]: # nears is equal
      merged.append(numbers[i] * 2)
      empty_count += 1
      i += 2
    else:
      merged.append(numbers[i])
      i += 1

  # return four elements
  result = merged + [''] * empty_count
  
  return result


def isMovePossible():
  for r in range(4):
    for c in range(4):
      if board[r][c] == '':
        return True  # have empty cells
      else: # check near cells for equal
        # up
        if r > 0 and board[r][c] == board[r-1][c]:
          return True
        # down
        if r < 3 and board[r][c] == board[r+1][c]:
          return True
        # left
        if c > 0 and board[r][c] == board[r][c-1]:
          return True
        # right
        if c < 3 and board[r][c] == board[r][c+1]:
          return True
  return False

def move(direction):
  global stopwatchRunning
  if not stopwatchRunning:
    return

  # make copy of board for comparse if future
  copyOfBoard = [row[:] for row in board]

  if (direction == "up" or direction == "down"):
    for c in range(4):
      col = [board[r][c] for r in range(4)]
      if (direction == "down"):
        col = list(reversed(compress(list(reversed(col)))))
      else:
        col = compress(col)

      for r in range(4):
        board[r][c] = col[r]

  elif (direction == "left" or direction == "right"):
    for r in range(4):
      row = board[r]
      if (direction == "right"):
        row = list(reversed(compress(list(reversed(row)))))
      else:
        row = compress(row)

      board[r] = row

  # check for changes
  if (copyOfBoard != board):
    if (any(2048 in row for row in board)): # get 2048
      stopwatchRunning = False
      updateBoard()
      messagebox.showinfo("You win", "Victory!")
    else:
      newNumber()
      updateBoard()
      if (not isMovePossible()):
        stopwatchRunning = False
        messagebox.showinfo("You lose", "Game over")

def updateBoard():
  for r in range(4):
    for c in range(4):
      cell_frame, cell_label = cells[r][c] # for formating
      value = board[r][c]
      
      cell_label.config(text=str(value)) # put text
      
      bg_color = cellsColors.get(value, "white") # set color
      
      # for Frame
      style_name_frame = f"Cell.{r}.{c}.TFrame"
      style.configure(style_name_frame, background=bg_color)
      cell_frame.configure(style=style_name_frame)

      # for Label
      style_name_label = f"Cell.{r}.{c}.TLabel"
      style.configure(style_name_label, background=bg_color)
      cell_label.configure(style=style_name_label)

root = Tk()
root.title("2048")
root.geometry("740x720")
# custom root theming
style = ttk.Style(root)
root.tk.call('source', 'breeze.tcl')
style.theme_use('Breeze')

mainFrame = ttk.Frame(root)
mainFrame.pack(fill=BOTH, expand=True, padx=3, pady=3)

torBar = ttk.Frame(mainFrame, height=20)
torBar.pack(fill=X)

newGameButton = ttk.Button(torBar, text="New", command=newGame)
newGameButton.pack(side=LEFT)

stopwatchStart = None
stopwatchRunning = False

stopwatchLabel = ttk.Label(torBar, text="0:00")
stopwatchLabel.pack(side=LEFT, expand=True)

helpButton = ttk.Button(torBar, text="Help", command=showHelp)
helpButton.pack(side=RIGHT)

gameBoard = ttk.Frame(mainFrame)
gameBoard.pack(fill=BOTH, expand=True)

for i in range(4):
  gameBoard.grid_rowconfigure(i, weight=1)
  gameBoard.grid_columnconfigure(i, weight=1)

board = [['' for _ in range(4)] for _ in range(4)]
cells = [['' for _ in range(4)] for _ in range(4)]

cellsColors = {
  0: "white",
  2: "#eee4da",
  4: "#ede0c8",
  8: "#f2b179",
  16: "#f59563",
  32: "#f67c5f",
  64: "#f65e3b",
  128: "#edcf72",
  256: "#edcc61",
  512: "#edc850",
  1024: "#edc53f",
  2048: "#edc22e"
}

for row in range(4):
  for col in range(4):
    cell = ttk.Frame(gameBoard, relief="solid", borderwidth=1)
    cell.grid(row=row, column=col, sticky="nsew", padx=1, pady=1)
    
    label = ttk.Label(cell, text=board[row][col], font=("default", 40), background="")
    label.place(relx=0.5, rely=0.5, anchor="center")

    cells[row][col] = (cell, label)

root.bind("<KeyPress>", keysHandle)

# comment to disable autostart
newGame()

root.mainloop()
