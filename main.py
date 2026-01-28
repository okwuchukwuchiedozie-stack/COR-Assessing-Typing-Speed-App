from tkinter import *
from tkinter import messagebox
import random
import time


TEST_DURATION = 60
SAMPLE_TEXTS = [
    "Environmental safety awareness focus on how human actions affect the ecosystem and provide guidance for sustainable practices. Climate change, pollution, and resource depletion are major issues faced by the environment. Encouraging individuals and organizations to adopt safer behaviors help in creating a sustainable environment that poses little or no threat to it's safety.",
    "The environment, a complex balance of living and non-living elements, is under unprecedented strain due to increasing demands for resources, energy, and land. Human activities, such as industrial processes, transportation, and consumption patterns, disrupt delicate ecosystems, leading to widespread pollution, habitat destruction, and the accelerated loss of biodiversity.",
    "Environmental safety awareness involves recognizing these intricate connections and understanding the impact of our daily actions. It is a proactive practice of protection, not just for the planet, but for human survival and well-being. By internalizing the risks posed by environmental degradation, we are driven to adopt sustainable practices, choose non-toxic chemicals, conserve water, and reduce our carbon footprint.",
    "Ultimately, fostering an environmental safety culture in our homes, workplaces, and communities is essential for creating safer living conditions and ensuring a healthy future for generations to come. Protecting our planet starts with individual actions and collective responsibility. Every action, whether big or small, contributes to the overall health of the environment."
]


class TypingSpeedApp:
    def __init__(self, root):
        self.window = root
        self.window.title("COR Typing Speed Test App")
        self.window.geometry("700x400")
        self.window.config(bg='#215E61')

        self.time_left = TEST_DURATION
        self.sample_text = ""
        self.start_time = None
        self.typing_started = False

        self.title_label = Label(
            root,
            text="Typing Speed Test",
            font=("Helvetica", 20, "bold"),
            bg='#F5FBE6'
        )
        self.title_label.pack(pady=10)

        self.result_label = Label(
            root,
            text=f"Results: WPM: 0 | Accuracy: 0% | Time Left: {TEST_DURATION}s",
            font=("Arial", 14),
            bg='#F5FBE6'
        )
        self.result_label.pack(pady=10)

        self.text_display = Text(
            root,
            wrap=WORD,
            width=60,
            height=8,
            font=("Arial", 14),
            padx=5,
            pady=5
        )
        self.text_display.pack(pady=10)
        self.text_display.config(state=DISABLED)

        self.entry_field = Entry(
            root,
            width=60,
            font=("Arial", 14)
        )
        self.entry_field.pack(pady=10)
        self.entry_field.bind("<KeyRelease>", self.start_timer)

        self.start_button = Button(
            root,
            text="Start/Reset",
            command=self.start_new_test,
            font=("Arial", 12)
        )
        self.start_button.pack(pady=10)

        self.start_new_test()


    def start_new_test(self):
        self.sample_text = random.choice(SAMPLE_TEXTS)
        self.time_left = TEST_DURATION
        self.start_time = None
        self.typing_started = False

        self.text_display.config(state=NORMAL)
        self.text_display.delete("1.0", END)
        self.text_display.insert(END, self.sample_text)
        self.text_display.config(state=DISABLED)

        self.entry_field.config(state=NORMAL)
        self.entry_field.delete(0, END)
        self.entry_field.focus_set()

        self.result_label.config(
            text=f"Results: WPM: 0 | Accuracy: 0% | Time Left: {TEST_DURATION}s"
        )

    def start_timer(self, event):
        if not self.typing_started:
            self.typing_started = True
            self.start_time = time.time()
            self.countdown()

    def countdown(self):
        if self.time_left > 0:
            self.result_label.config(
                text=f"Results: WPM: 0 | Accuracy: 0% | Time Left: {self.time_left}s"
            )
            self.time_left -= 1
            self.window.after(1000, self.countdown)
        else:
           self.calculate_results()

    def calculate_results(self):
        self.entry_field.config(state=DISABLED)

        user_input = self.entry_field.get()
        total_time = TEST_DURATION

        correct_chars = 0
        for i, char in enumerate(user_input):
            if i < len(self.sample_text) and char == self.sample_text[i]:
                correct_chars += 1

        accuracy = (correct_chars / len(self.sample_text)) * 100

        typed_words = len(user_input.split())
        wpm = (typed_words / total_time) * 60

        result_text = f"Results: WPM: {wpm:.2f} | Accuracy: {accuracy:.2f}% | Time: {total_time}s"
        self.result_label.config(text=result_text)
        messagebox.showinfo("Test Results", f"Your Typing Speed:\n{result_text}")



if __name__ == "__main__":
    window = Tk()
    app = TypingSpeedApp(window)
    window.mainloop()