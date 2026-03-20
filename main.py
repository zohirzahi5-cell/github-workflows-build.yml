from kivy.app import App
from kivy.uix.widget import Widget
from kivy.properties import NumericProperty, ReferenceListProperty, ObjectProperty
from kivy.vector import Vector
from kivy.clock import Clock
from random import randint

class SnakePart(Widget):
    pass

class GameWidget(Widget):
    snake = ObjectProperty(None)
    food = ObjectProperty(None)
    score = NumericProperty(0)
    
    # اتجاه الحركة (يمكن تغييره عبر الأزرار أو السحب)
    direction_x = NumericProperty(20)
    direction_y = NumericProperty(0)
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.snake_parts = []
        self.snake_size = 20

    def start_game(self):
        self.score = 0
        # إعادة تعيين الثعبان
        for part in self.snake_parts:
            self.remove_widget(part)
        self.snake_parts = []
        
        # إنشاء رأس الثعبان
        head = SnakePart(size=(self.snake_size, self.snake_size), pos=(self.center_x, self.center_y))
        self.add_widget(head)
        self.snake_parts.append(head)
        
        self.move_food()
        Clock.schedule_interval(self.update, 0.1)

    def move_food(self):
        # تحريك الطعام لمكان عشوائي
        self.food.pos = (randint(0, self.width - self.snake_size), 
                         randint(0, self.height - self.snake_size))

    def update(self, dt):
        if not self.snake_parts:
            return

        # تحريك الجسم (كل جزء يأخذ مكان الذي قبله)
        for i in range(len(self.snake_parts) - 1, 0, -1):
            self.snake_parts[i].pos = self.snake_parts[i-1].pos

        # تحريك الرأس
        head = self.snake_parts[0]
        new_x = head.x + self.direction_x
        new_y = head.y + self.direction_y
        
        # التفاف الشاشة (إذا خرج من جهة يظهر من الأخرى)
        if new_x > self.width: new_x = 0
        if new_x < 0: new_x = self.width - self.snake_size
        if new_y > self.height: new_y = 0
        if new_y < 0: new_y = self.height - self.snake_size
        
        head.pos = (new_x, new_y)

        # التحقق من أكل الطعام
        if head.collide_widget(self.food):
            self.score += 1
            self.move_food()
            # إضافة جزء جديد
            new_part = SnakePart(size=(self.snake_size, self.snake_size), pos=head.pos) # يتم تصحيح الموقع في الدورة القادمة
            self.snake_parts.append(new_part)
            self.add_widget(new_part)

        # التحقق من الاصطدام بالنفس
        if len(self.snake_parts) > 1:
            for part in self.snake_parts[1:]:
                if head.collide_widget(part):
                    Clock.unschedule(self.update)
                    print("Game Over!")

    def on_touch_up(self, touch):
        # التحكم باللمس (السحب لتحديد الاتجاه)
        dx = touch.x - touch.opos[0]
        dy = touch.y - touch.opos[1]
        
        if abs(dx) > abs(dy): # حركة أفقية
            if dx > 0: # يمين
                self.direction_x = self.snake_size
                self.direction_y = 0
            else: # يسار
                self.direction_x = -self.snake_size
                self.direction_y = 0
        else: # حركة رأسية
            if dy > 0: # فوق
                self.direction_x = 0
                self.direction_y = self.snake_size
            else: # أسفل
                self.direction_x = 0
                self.direction_y = -self.snake_size

class SnakeApp(App):
    def build(self):
        game = GameWidget()
        game.start_game()
        return game

if __name__ == '__main__':
    SnakeApp().run()
