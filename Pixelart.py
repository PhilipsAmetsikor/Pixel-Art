#Ametsikor Philips
#Pixel_art
#12/14/22


from graphics import *
from button import *
from math import sqrt



class Square:
    """ A Square object appears as a (colored-in) square.
        The Square knows when it's clicked on, what color it is.
        The Square also can highlight and unhighlight itself.
    """

    def __init__(self, win, center, size, color):
        """ win: GraphWin object
            center: Point object, specifying the center of the Square
            size: int or float, specifying the length of the side of the Square
            color: string specifying color of the Square

            Creates and draws the Square in the win object.
        """

        self.size = size
        self.color = color
        x = center.getX()
        y = center.getY()
        self.win = win
        self.xmin, self.xmax = x - self.size/2, x + self.size/2
        self.ymin, self.ymax = y - self.size/2, y + self.size/2
        
       
        self.center = center
        square = Rectangle(Point(self.xmin, self.ymin),Point(self.xmax, self.ymax))
        
        square.setFill(self.color)
        self.square = square
        square.draw(win)



    def isClicked(self, p):
        """ p: Point object
            Returns True if p is inside the Square, False otherwise.
        """
        
        if self.xmin <= p.getX() <= self.xmax and self.ymin <= p.getY() <= self.ymax:
                return True
        else:
            return False




    def getColor(self):
        return self.color

    def changeColor(self, newcolor):
        """ newcolor: string specifying color
            Changes the color of the Square
        """
        self.color = newcolor
        self.square.setFill(newcolor)

       

    def highlight(self):
        """ Make the outline thick and red """
        self.square.setWidth(2)
        self.square.setOutline("red")


    def unhighlight(self):
        """ Make the outline thin and gray """
        self.square.setWidth(1)
        self.square.setOutline("black")
        

class Canvas:
    """ Object filled with rows and columns of Squares.
        Canvas knows the current color, can determine which Square is clicked on,
        and changes that Square to the current color.
    """

    def __init__(self, win, pt, rows, columns, size, color):
        """ win: GraphWin object
            pt: Point object, specifies lower-left coordinate.
            columns, rows: int indicating number of rows and columns of Square objects
            size: int or float, size of the Square objects
            color: initial color of the Square objects

            Creates and draws the Canvas in the win object.
        """
        self.win = win
        self.win.setCoords= win.setCoords
       
        self.rows = rows
        self.columns = columns
        self.color = color
        self.pt = pt
        self.size = size
        # grid markers

        
        self.grid = {}

        for r in range(self.rows):
            for c in range(self.rows):
               center = Point(c * size + size/2,r*size + size/2)
               self.grid[ (c,r) ] = Square(win,center,size,color)
        update()
        
        

    def getSqColor(self, i, j):
        """ Gets the color of the Square at i-th column and j-th row """
        if i in range(self.rows) and j in range(self.columns):
            square = self.grid[(i,j)]
            return square.getColor()
        
    
    def changeCurrentColor(self, newcolor):
        """ Changes current color to newcolor. """
        self.color = newcolor

    def isClicked(self, p):
        """ p: Point object
            Returns True if p is inside the Canvas, False otherwise.
        """
        pt = self.pt
        
        if pt.getX() <= p.getX() <= self.columns *self.size and pt.getY() <= p.getY() <= self.rows*self.size:
             return True

        else :
         
          return False
      

    def changeSquare(self, p):
        """ p: Point object
            Changes the Square clicked by the Point p to the current color.
        """
        for sqdict, sq in self.grid.items():
            if sq.isClicked(p):
                sq.changeColor(self.color)
        

class Controls:
    """ Control panel.
        Has the color palette, and the Draw button.
    """

    def __init__(self, win, P1, P2, sqsize):
        """ win: GraphWin object
            P1, P2: Point objects, lower-left and upper-right points
            sqsize : int or float, size of the squares in the color palette.
        """
        self.win = win
        self.P1 = P1
        self.P2 = P2
        self.controls = Rectangle(P1,P2)
        self.sqsize = sqsize
        self.controls.setFill("gray")
        self.controls.draw(win)

        self.colorPalette = [Square( win, Point(P1.x + sqsize + 11, P1.y + sqsize -15), self.sqsize, "black"),
                     Square( win, Point(P1.x + sqsize + 56, P1.y + sqsize -15), self.sqsize, "grey"),
                     Square( win, Point(P1.x + sqsize + 101, P1.y + sqsize -15), self.sqsize, "white"),
                     Square( win, Point(P1.x + sqsize + 146, P1.y + sqsize -15), self.sqsize, "red"), #added a few Ghanaian colours to it
                     Square( win, Point(P1.x + sqsize + 191, P1.y + sqsize -15), self.sqsize, "yellow"),
                     Square( win, Point(P1.x + sqsize + 236, P1.y + sqsize -15), self.sqsize, "green"),         
                    ]

        
        center = Point(P2.x - sqsize -10, P1.y + sqsize -15 )
        self.button = Button(win, center, sqsize + 10, sqsize , "DRAW")
        self.button.activate()



    def isClicked(self, p):
        """ p: Point object
            Returns True if p is inside the Controls, False otherwise
        """
        if self.P1.getX() <= p.getX() <= self.P2.getX() and self.P1.getY() <= p.getY() <= self.P2.getY():
            return True
        else:
            return False
        
        

    def ColorIsClicked(self, p):
        """ p: Point object
            If clicked on a color square in the color palette, return True.
            Otherwise return False.
        """
        for sq in self.colorPalette:
            if sq.isClicked(p):
                sq.highlight()
                return True
            else:
                sq.unhighlight()
            
        return False
        



    def getClickedColor(self, p):
        """ p: Point object inside a color square in the color palette.
            Return the color of the square.
        """
        for sq in self.colorPalette:
            if sq.isClicked(p):
                return sq.getColor()
            

    def DRAWClicked(self, p):
        """ True if p is inside the DRAW button, False otherwise. """
        return self.button.clicked(p)



class PixelArt:
    """ Combines the following:
        A GraphWin object for this application
        The Canvas object
        The Controls object
        The drawing square where the pixel art will be drawn.
    """

    def __init__(self):
        # This constructor method is already written for you.
        self.win = GraphWin("Pixel Art", 640, 640 + 50, autoflush = False)
        self.win.setCoords(0, 0, 640, 640+50)
        self.controls = Controls(self.win, Point(0,640), Point(640-50, 640+50), 40)
        self.drawing = Rectangle(Point(640-50, 640), Point(640, 640+50))
        self.drawing.setFill("white")
        self.drawing.draw(self.win)
        self.columns, self.rows = 16, 16
        self.canvas = Canvas(self.win, Point(0,0), self.columns, self.rows, 40, "white")
        update()

    def drawPixelArt(self):
        """ Draws the pixe art in the center of the Drawing rectangle,
            with pixels corresponding to the squares in the Canvas.
        """
        canvas = self.canvas
        x, y = 600, 650
        for c in range(self.columns):
            for r in range(self.rows):
                p = Point(x+c*2, y+r*2)
                color = canvas.getSqColor(c,r)
                p.setOutline(color)
                p.draw(self.win)


    def handleClick(self, p):
        """ Handles a click, as appropriate. """

        # your code goes here
        
        controls = self.controls
        canvas = self.canvas 

       
            
        if canvas.isClicked(p):
            canvas.changeSquare(p)
            
        if controls.ColorIsClicked(p):
            color = controls.getClickedColor(p)
            canvas.changeCurrentColor(color)

        if controls.DRAWClicked(p):
            PixelArt.drawPixelArt(self)

        
        update()  # End this method with an a call to update the GraphWin object
 

    def runApp(self):
        """ Runs the PixelArt app """
        # This method is already written for you.
        while self.win.isOpen():
            click = self.win.checkMouse()
            if click:
                self.handleClick(click)
        self.win.close()
        

def run_PixelArt():
    # This function is already written for you.
    app = PixelArt()
    app.runApp()

    
          
if __name__ == "__main__":
    run_PixelArt()
    

    
