from tkinter import Tk, Label, Button, filedialog, Canvas, PhotoImage
from PIL import Image, ImageTk, ImageEnhance

class PhotoEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("Photo Editor")
        self.image = None
        self.img_display = None

        # GUI Elements
        self.label = Label(root, text="Photo Editor", font=("Arial", 16))
        self.label.pack()

        self.canvas = Canvas(root, width=500, height=500, bg="gray")
        self.canvas.pack()

        self.open_button = Button(root, text="Open Image", command=self.open_image)
        self.open_button.pack()

        self.rotate_button = Button(root, text="Rotate 90°", command=self.rotate_image)
        self.rotate_button.pack()

        self.brightness_button = Button(root, text="Increase Brightness", command=self.increase_brightness)
        self.brightness_button.pack()

        self.save_button = Button(root, text="Save Image", command=self.save_image)
        self.save_button.pack()

    def open_image(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png;*.jpg;*.jpeg;*.bmp")])
        if file_path:
            self.image = Image.open(file_path)
            self.display_image()

    def display_image(self):
        self.img_display = ImageTk.PhotoImage(self.image.resize((500, 500)))
        self.canvas.create_image(250, 250, image=self.img_display)

    def rotate_image(self):
        if self.image:
            self.image = self.image.rotate(90, expand=True)
            self.display_image()

    def increase_brightness(self):
        if self.image:
            enhancer = ImageEnhance.Brightness(self.image)
            self.image = enhancer.enhance(1.5)  # Increase brightness by 50%
            self.display_image()

    def save_image(self):
        if self.image:
            file_path = filedialog.asksaveasfilename(defaultextension=".png",
                                                     filetypes=[("PNG files", "*.png"),
                                                                ("JPEG files", "*.jpg"),
                                                                ("All files", "*.*")])
            if file_path:
                self.image.save(file_path)

# Run the application
if __name__ == "__main__":
    root = Tk()
    app = PhotoEditor(root)
    root.mainloop()
