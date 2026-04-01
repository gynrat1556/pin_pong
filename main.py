import arcade

class Bar(arcade.Sprite):
    def __init__(self):
        super().__init__('source/images/bar.png', 0.08)
        self.SPEED = 5

    def setup(self, start_x_pos, start_y_pos):
        self.center_x = start_x_pos
        self.center_y = start_y_pos

    def  update(self, RIGHT_BORDER):
        self.center_x += self.change_x

        LEFT_BORDER = 0
        if self.left <= LEFT_BORDER or self.right >= RIGHT_BORDER:
            self.change_x = 0

class Ball(arcade.Sprite):
    def __init__(self):
        super().__init__('source/images/ball.png', 0.075)
        self.SPEED = 7

    def setup(self, start_x_pos, start_y_pos):
        self.center_x = start_x_pos
        self.center_y = start_y_pos
        self.change_x = self.SPEED
        self.change_y = self.SPEED

    def update(self, RIGHT_BORDER, TOP_BORDER):
        self.center_x += self.change_x
        self.center_y += self.change_y

        LEFT_BORDER = 0
        if self.left <= LEFT_BORDER or self.right >= RIGHT_BORDER:
            self.change_x = -self.change_x

        BOTTOM_BORDER = 0
        if self.bottom <= BOTTOM_BORDER or self.top >= TOP_BORDER:
            self.change_y = -self.change_y

class Game(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        self.ball = Ball()
        self.bar = Bar()
        self.score = 0
        self.is_lose = False
        self.setup()

    def setup(self):
        self.ball.setup(self.width/2, self.height/2)
        self.bar.setup(self.width/2, self.height/10)

    def on_draw(self):
        self.clear((0, 125, 0))
        if not self.is_lose:
            self.ball.draw()
            self.bar.draw()
            arcade.draw_text(f'Score: {self.score}',30, self.height-30, (255,255,255), 20 )
        else:
            arcade.draw_text('YOU LOST', self.width/2-130, self.height/2, (255,255,255), 40 )
            arcade.draw_text(f'Score: {self.score}', self.width / 2 - 50, self.height / 2-40, (255, 255, 255), 20)

    def update(self, delta_time):
        if not self.is_lose:
            self.ball.update(self.width, self.height)
            self.bar.update(self.width)

            if arcade.check_for_collision(self.bar, self.ball):
                self.ball.change_y = -self.ball.change_y
                self.score += 1

                if self.ball.bottom <= self.bar.top:
                    self.ball.bottom = self.bar.top

            BOTTOM_BORDER = 0
            if self.ball.bottom <= BOTTOM_BORDER:
                self.is_lose = True

    def on_key_press(self, key, modifier):
        if key == arcade.key.A:
            self.bar.change_x = -self.bar.SPEED
        if key == arcade.key.D:
            self.bar.change_x = self.bar.SPEED
        if key == arcade.key.S:
            self.ball.SPEED += 0.5
            self.ball.change_y = self.ball.SPEED
            self.ball.change_x = self.ball.SPEED


        if key == arcade.key.SPACE:
            self.score = 0
            self.is_lose = False
            self.ball.setup(self.width / 2, self.height / 2)
            self.bar.setup(self.width / 2, self.height / 10)


    def on_key_release(self, key, modifier):
        if key == arcade.key.A or key == arcade.key.D:
            self.bar.change_x = 0

SCREEN_WIDTH = 400
SCREEN_HEIGHT = 533
SCREEN_TITTLE = 'PIN-PONG'

game = Game(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITTLE)
arcade.run()

#pip = python installer of package
#99
#10000000000000000