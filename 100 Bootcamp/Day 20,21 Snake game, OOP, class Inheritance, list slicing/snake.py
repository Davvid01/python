from turtle import Turtle

STARTING_POSITIONS = [(0,0),(-20,0),(-40,0)] #CONSTANTS  in python are written with capitalized letters
#Stała to nazwa, której wartość ma się nie zmieniać.Wielkie litery to tylko konwencja, czyli umowa z programistą: "tej wartości nie zmieniaj".
MOVE_DISTANCE = 20
UP=  90
RIGHT=0
LEFT=180
DOWN=270
class Snake_class:

    def __init__(self):
        self.segments = [] #attribute, need self when working within a class
        self.generate_body() #creating method which will do everything
        self.head = self.segments[0]



    def generate_body(self):

        for position in STARTING_POSITIONS:
            self.add_segment(position)

    def moving_segments(self):
        for seg_num in range(len(self.segments)-1,0,-1):
            new_x = self.segments[seg_num-1].xcor()
            new_y = self.segments[seg_num-1].ycor()
            self.segments[seg_num].goto(new_x,new_y)
        self.segments[0].forward(MOVE_DISTANCE)

    def add_segment(self, position):
        new_segment = Turtle("square")
        new_segment.color("white")
        new_segment.goto(position)
        self.segments.append(new_segment)
    
    def extend(self):
        #add a new segment to the snake
        self.add_segment(self.segments[-1].position())

    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)
    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)
    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)
    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)
