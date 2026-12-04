import random
import tkinter as tk

# 遊戲參數設定
WIDTH = 600
HEIGHT = 400
CELL_SIZE = 20
SPEED = 120  # 移動速度 (毫秒，數字越小越快)


class SnakeGame:

  def __init__(self, root):
    self.root = root
    self.root.title("Python 貪食蛇")
    self.root.resizable(False, False)

    # 畫布設定
    self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="#1e1e1e")
    self.canvas.pack()

    # 綁定鍵盤事件
    self.root.bind("<KeyPress>", self.change_direction)

    self.reset_game()

  def reset_game(self):
    self.snake = [(100, 100), (80, 100), (60, 100)]
    self.direction = "Right"
    self.next_direction = "Right"
    self.score = 0
    self.game_over = False
    self.food = self.spawn_food()
    self.update()

  def spawn_food(self):
    while True:
      x = random.randint(0, (WIDTH // CELL_SIZE) - 1) * CELL_SIZE
      y = random.randint(0, (HEIGHT // CELL_SIZE) - 1) * CELL_SIZE
      if (x, y) not in self.snake:
        return (x, y)

  def change_direction(self, event):
    key = event.keysym
    opposites = {"Up": "Down", "Down": "Up", "Left": "Right", "Right": "Left"}

    # 支援方向鍵與 WASD
    key_map = {"w": "Up", "s": "Down", "a": "Left", "d": "Right"}
    key = key_map.get(key.lower(), key)

    if key in opposites and opposites[key] != self.direction:
      self.next_direction = key
    elif key == "space" and self.game_over:
      self.reset_game()

  def move_snake(self):
    self.direction = self.next_direction
    head_x, head_y = self.snake[0]

    if self.direction == "Up":
      head_y -= CELL_SIZE
    elif self.direction == "Down":
      head_y += CELL_SIZE
    elif self.direction == "Left":
      head_x -= CELL_SIZE
    elif self.direction == "Right":
      head_x += CELL_SIZE

    new_head = (head_x, head_y)

    # 碰撞檢測（撞牆或撞到自己）
    if (
        head_x < 0
        or head_x >= WIDTH
        or head_y < 0
        or head_y >= HEIGHT
        or new_head in self.snake
    ):
      self.game_over = True
      return

    self.snake.insert(0, new_head)

    # 吃到食物
    if new_head == self.food:
      self.score += 10
      self.food = self.spawn_food()
    else:
      self.snake.pop()

  def draw(self):
    self.canvas.delete("all")

    # 畫食物
    fx, fy = self.food
    self.canvas.create_oval(
        fx + 2,
        fy + 2,
        fx + CELL_SIZE - 2,
        fy + CELL_SIZE - 2,
        fill="#ff4d4d",
        outline="",
    )

    # 畫蛇
    for i, (sx, sy) in enumerate(self.snake):
      color = "#4caf50" if i == 0 else "#81c784"  # 蛇頭顏色較深
      self.canvas.create_rectangle(
          sx + 1,
          sy + 1,
          sx + CELL_SIZE - 1,
          sy + CELL_SIZE - 1,
          fill=color,
          outline="",
      )

    # 顯示分數
    self.canvas.create_text(
        50,
        20,
        text=f"分數: {self.score}",
        fill="white",
        font=("Arial", 14, "bold"),
    )

    # 遊戲結束畫面
    if self.game_over:
      self.canvas.create_text(
          WIDTH // 2,
          HEIGHT // 2 - 20,
          text="GAME OVER",
          fill="#ff4d4d",
          font=("Arial", 32, "bold"),
      )
      self.canvas.create_text(
          WIDTH // 2,
          HEIGHT // 2 + 20,
          text="按空白鍵 (Space) 重新開始",
          fill="white",
          font=("Arial", 14),
      )

  def update(self):
    if not self.game_over:
      self.move_snake()
      self.draw()
      self.root.after(SPEED, self.update)
    else:
      self.draw()


if __name__ == "__main__":
  root = tk.Tk()
  game = SnakeGame(root)
  root.mainloop()