import wx
import os


class BMICalculator(wx.Frame):
    def __init__(self):
        super().__init__(parent=None, title="BMI Calculator with Unit Converter", size=(420, 520))

        notebook = wx.Notebook(self)

        # bmi(no changes made )
        panel = wx.ScrolledWindow(notebook, style=wx.VSCROLL | wx.HSCROLL)
        panel.SetBackgroundColour(wx.Colour(235, 245, 255))
        panel.SetScrollRate(20, 20)   # vertical scroll speed

        vbox = wx.BoxSizer(wx.VERTICAL)

        # -----------------------------
        # Weight Input + Units
        # -----------------------------
        vbox.Add(wx.StaticText(panel, label="Enter Weight:"),
                 flag=wx.LEFT | wx.TOP, border=10)

        self.weight_input = wx.TextCtrl(panel)
        vbox.Add(self.weight_input, flag=wx.EXPAND |
                 wx.LEFT | wx.RIGHT, border=10)

        self.weight_unit = wx.ComboBox(
            panel, choices=["kg", "g", "lb"], style=wx.CB_READONLY)
        self.weight_unit.SetValue("kg")
        vbox.Add(self.weight_unit, flag=wx.LEFT | wx.RIGHT | wx.TOP, border=10)

        # -----------------------------
        # Height Input + Units
        # -----------------------------
        vbox.Add(wx.StaticText(panel, label="Enter Height:"),
                 flag=wx.LEFT | wx.TOP, border=10)

        self.height_input = wx.TextCtrl(panel)
        vbox.Add(self.height_input, flag=wx.EXPAND |
                 wx.LEFT | wx.RIGHT, border=10)

        self.height_unit = wx.ComboBox(
            panel, choices=["m", "cm", "ft"], style=wx.CB_READONLY)
        self.height_unit.SetValue("cm")
        vbox.Add(self.height_unit, flag=wx.LEFT | wx.RIGHT | wx.TOP, border=10)

        # -----------------------------
        # Calculate Button
        # -----------------------------
        button = wx.Button(panel, label="Calculate BMI")
        button.Bind(wx.EVT_BUTTON, self.on_calculate)
        vbox.Add(button, flag=wx.ALL | wx.CENTER, border=10)

        # -----------------------------
        # Result Label (BMI + Category)
        # -----------------------------
        self.result_label = wx.StaticText(
            panel, label="", style=wx.ALIGN_CENTER)
        self.result_label.SetBackgroundColour(
            wx.Colour(255, 255, 230))  # light yellow background
        font = self.result_label.GetFont()
        font.SetPointSize(16)
        font.SetWeight(wx.FONTWEIGHT_BOLD)
        self.result_label.SetFont(font)
        vbox.Add(self.result_label, flag=wx.ALL | wx.EXPAND, border=10)

        # -----------------------------
        # Advice Label (Nutrition + Exercise)
        # -----------------------------
        self.advice_label = wx.StaticText(panel, label="", style=wx.ALIGN_LEFT)
        font = self.advice_label.GetFont()
        font.SetPointSize(11)
        self.advice_label.SetFont(font)
        vbox.Add(self.advice_label, flag=wx.ALL | wx.EXPAND, border=10)

        # -----------------------------
        # Images: Food + Exercise
        # -----------------------------
        hbox_images = wx.BoxSizer(wx.HORIZONTAL)

        # Empty placeholders; will be updated after BMI calculation
        empty_bmp = wx.Bitmap(120, 120)
        self.food_image_ctrl = wx.StaticBitmap(panel, bitmap=empty_bmp)
        self.exercise_image_ctrl = wx.StaticBitmap(panel, bitmap=empty_bmp)

        hbox_images.Add(self.food_image_ctrl,
                        flag=wx.ALL | wx.EXPAND, border=5)
        hbox_images.Add(self.exercise_image_ctrl,
                        flag=wx.ALL | wx.EXPAND, border=5)

        vbox.Add(hbox_images, flag=wx.ALL | wx.CENTER, border=5)

        # adding panel to notebook
        panel.SetSizer(vbox)
        vbox.Fit(panel)
        notebook.AddPage(panel, "BMI Calculator")
        #

        # -----------------------------
        # TAB 2: Unit Converter
        # -----------------------------
        unit_panel = wx.Panel(notebook)
        unit_panel.SetBackgroundColour(wx.Colour(240, 250, 240))

        unit_vbox = wx.BoxSizer(wx.VERTICAL)

        unit_vbox.Add(wx.StaticText(unit_panel, label="Unit Converter"),
                      flag=wx.ALL | wx.CENTER, border=10)

        # VALUE INPUT
        self.unit_value = wx.TextCtrl(unit_panel)
        unit_vbox.Add(self.unit_value, flag=wx.EXPAND | wx.ALL, border=10)

        # FROM UNIT
        self.from_unit = wx.ComboBox(
            unit_panel,
            choices=["kg", "g", "lb", "m", "cm", "ft"],
            style=wx.CB_READONLY
        )
        self.from_unit.SetValue("kg")
        unit_vbox.Add(self.from_unit, flag=wx.ALL | wx.EXPAND, border=10)

        # TO UNIT
        self.to_unit = wx.ComboBox(
            unit_panel,
            choices=["kg", "g", "lb", "m", "cm", "ft"],
            style=wx.CB_READONLY
        )
        self.to_unit.SetValue("g")
        unit_vbox.Add(self.to_unit, flag=wx.ALL | wx.EXPAND, border=10)

        # CONVERT BUTTON
        convert_btn = wx.Button(unit_panel, label="Convert")
        convert_btn.Bind(wx.EVT_BUTTON, self.on_convert)
        unit_vbox.Add(convert_btn, flag=wx.ALL | wx.CENTER, border=10)

        # RESULT
        self.convert_result = wx.StaticText(unit_panel, label="")
        font = self.convert_result.GetFont()
        font.SetPointSize(20)
        font.SetWeight(wx.FONTWEIGHT_BOLD)
        self.convert_result.SetFont(font)
        unit_vbox.Add(self.convert_result, flag=wx.ALL | wx.CENTER, border=10)

        unit_panel.SetSizer(unit_vbox)
        notebook.AddPage(unit_panel, "Unit Converter")

        #

        # sizing
        main_sizer = wx.BoxSizer(wx.VERTICAL)
        main_sizer.Add(notebook, 1, wx.EXPAND)
        self.SetSizer(main_sizer)
        self.panel = panel  # store panel for later layout updates
        self.Show()
        #

    def on_calculate(self, event):
        try:
            weight = float(self.weight_input.GetValue())
            height = float(self.height_input.GetValue())
        except ValueError:
            wx.MessageBox("Please enter valid numbers!",
                          "Error", wx.OK | wx.ICON_ERROR)
            return

        # -----------------------------
        # Convert WEIGHT to KG
        # -----------------------------
        unit_w = self.weight_unit.GetValue()
        if unit_w == "kg":
            weight_kg = weight
        elif unit_w == "g":
            weight_kg = weight / 1000
        else:  # lb
            weight_kg = weight * 0.453592

        # -----------------------------
        # Convert HEIGHT to METERS
        # -----------------------------
        unit_h = self.height_unit.GetValue()
        if unit_h == "m":
            height_m = height
        elif unit_h == "cm":
            height_m = height / 100
        else:  # ft
            height_m = height * 0.3048

        if weight_kg <= 0 or height_m <= 0:
            wx.MessageBox("Values must be positive!",
                          "Error", wx.OK | wx.ICON_ERROR)
            return

        # -----------------------------
        # BMI Calculation
        # -----------------------------
        bmi = round(weight_kg / (height_m ** 2), 2)

        # Determine Category, Advice, Colours and Image Paths
        if bmi < 18.5:
            category = "Underweight"
            advice = (
                "Nutrition:\n"
                "- Aim for caloric surplus: 250-500 calories above maintenance daily.\n"
                "- High-calorie nutrient-dense foods: nuts, avocados, full-fat dairy, nut butters.\n"
                "- Protein: 1.6-2.2g/kg bodyweight from eggs, chicken, salmon, Greek yogurt.\n"
                "- Frequent meals: 5-6 per day including shakes with oats, banana, peanut butter.\n"
                "- Complex carbs: rice, potatoes, pasta; add olive oil to meals for extra calories.\n"

                "Exercise:\n"
                "- Strength training 3-4x/week: full-body compounds like squats, deadlifts (3x8-12 reps).\n"
                "- Moderate weights, progressive overload to build muscle mass.\n"
                "- Limit cardio to 1-2 short sessions (20 min) to preserve calories.\n"
                "- Bodyweight exercises: push-ups, pull-ups, lunges for beginners.\n"
                "- Rest 48 hours between sessions; focus on recovery and sleep.\n")

            text_colour = wx.Colour(220, 20, 60)       # red
            bg_colour = wx.Colour(255, 220, 220)       # light red/pink
            food_img = "high_calorie_food.png"
            exercise_img = "strength_training.png"

        elif 18.5 <= bmi < 24.9:
            category = "Normal"
            advice = (
                "Nutrition:\n"
                "- Balanced macros: 40% carbs, 30% protein, 30% healthy fats.\n"
                "- Whole foods: lean meats, fish, eggs, quinoa, sweet potatoes, vegetables.\n"
                "- 3-5 meals/day; time carbs around workouts for energy.\n"
                "- Hydration: 3+ liters water; include electrolytes if active.\n"
                "- Maintenance calories or slight surplus for muscle gain.\n\n"

                "Exercise:\n"
                "- Balanced program: strength training 4x/week + cardio 2x/week.\n"
                "- Split routine: push-pull-legs or upper-lower; 3-4 sets of 8-12 reps.\n"
                "- HIIT 20-30 min 2x/week; steady-state cardio 30-45 min.\n"
                "- Core work 3x/week: planks, Russian twists.\n"
                "- Progressive overload with good form.\n"
            )
            text_colour = wx.Colour(0, 150, 0)         # green
            bg_colour = wx.Colour(220, 255, 220)       # light green
            food_img = "balanced_food.png"
            exercise_img = "strength_training.png"

        elif 25 <= bmi < 29.9:
            category = "Overweight"
            advice = (
                "Nutrition:\n"
                "- Caloric deficit: 300-500 calories below maintenance.\n"
                "- High protein: 1.6-2.2g/kg from chicken breast, turkey, fish, cottage cheese.\n"
                "- Low-glycemic carbs: oats, berries, leafy greens, broccoli.\n"
                "- Healthy fats in moderation: 20-25% calories from nuts, avocado, olive oil.\n"
                "- Meal prep focus: high-volume low-calorie foods to stay full.\n\n"

                "Exercise:\n"
                "- Strength training 4x/week: compound lifts + isolation (3x10-15 reps).\n"
                "- Cardio 3-5x/week: 30-45 min moderate intensity (brisk walking, cycling).\n"
                "- HIIT 2x/week: 20 min circuits to boost metabolism.\n"
                "- NEAT emphasis: 8-10k steps daily.\n"
                "- Track progress with measurements, not just scale.\n"
            )
            text_colour = wx.Colour(220, 20, 60)       # red
            bg_colour = wx.Colour(255, 230, 210)       # light orange/red
            food_img = "weight_loss_food.png"
            exercise_img = "strength_training.png"

        else:
            category = "Obese"
            advice = (
                "Nutrition:\n"
                "- Moderate deficit: 500 calories below maintenance; prioritize protein.\n"
                "- Very high protein: 2.0-2.5g/kg to preserve muscle during weight loss.\n"
                "- Fiber-rich vegetables unlimited: spinach, cauliflower, zucchini.\n"
                "- Minimal processed carbs; focus on whole grains sparingly.\n"
                "- Weekly refeed days with higher carbs to boost metabolism.\n\n"


                "Exercise:\n"
                "- Resistance training 3-4x/week: full-body or upper-lower split.\n"
                "- Low-impact cardio: swimming, elliptical, rowing 40 min 4-5x/week.\n"
                "- Circuit training: combine strength + cardio supersets.\n"
                "- Focus on form and consistency over intensity initially.\n"
                "- Mobility work daily to prevent injury.\n"


            )
            text_colour = wx.Colour(220, 20, 60)       # red
            bg_colour = wx.Colour(255, 210, 210)       # stronger light red
            food_img = "weight_loss_food.png"
            exercise_img = "strength_training.png"

        # -----------------------------
        # Update Result + Colours
        # -----------------------------
        self.result_label.SetLabel(f"BMI: {bmi}  |  Category: {category}")
        self.result_label.SetForegroundColour(text_colour)
        self.result_label.SetBackgroundColour(bg_colour)

        self.advice_label.SetLabel(f"Advice:\n{advice}")
        self.advice_label.SetForegroundColour(text_colour)

        # -----------------------------
        # Update Images
        # -----------------------------
        self.set_images(food_img, exercise_img)

        self.panel.Layout()
        self.panel.FitInside()

    def set_images(self, food_path, exercise_path):
        """Load and show food + exercise images using relative paths."""

        def load_image(full_path, width=220, height=220):
            if not os.path.exists(full_path):
                return wx.Bitmap(width, height)

            img = wx.Image(full_path, wx.BITMAP_TYPE_ANY)
            img = img.Scale(width, height, wx.IMAGE_QUALITY_HIGH)
            return wx.Bitmap(img)

        # Images are in the SAME folder as this .py file
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))

        food_full_path = os.path.join(BASE_DIR, food_path)
        exercise_full_path = os.path.join(BASE_DIR, exercise_path)

        self.food_image_ctrl.SetBitmap(load_image(food_full_path))
        self.exercise_image_ctrl.SetBitmap(load_image(exercise_full_path))

    # =================================================
    # NEW: UNIT CONVERSION LOGIC
    # =================================================

    def on_convert(self, event):
        try:
            value = float(self.unit_value.GetValue())
        except ValueError:
            wx.MessageBox("Enter a valid number",
                          "Error", wx.OK | wx.ICON_ERROR)
            return

        conversions = {"kg": 1, "g": 0.001, "lb": 0.453592,
                       "m": 1, "cm": 0.01, "ft": 0.3048}

        from_u = self.from_unit.GetValue()
        to_u = self.to_unit.GetValue()

        if (from_u in ["kg", "g", "lb"]) != (to_u in ["kg", "g", "lb"]):
            wx.MessageBox("Cannot convert weight ↔ length",
                          "Error", wx.OK | wx.ICON_ERROR)
            return

        result = value * conversions[from_u] / conversions[to_u]
        self.convert_result.SetLabel(f"Result: {round(result, 4)} {to_u}")
    # --------------------------------------


if __name__ == "__main__":
    app = wx.App()
    frame = BMICalculator()
    app.MainLoop()
