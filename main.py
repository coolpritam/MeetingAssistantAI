import customtkinter as ctk

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class MeetingAssistantApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Meeting Assistant AI")
        self.geometry("1000x700")
        self.minsize(900, 600)

        self.create_widgets()

    def create_widgets(self):
        title = ctk.CTkLabel(
            self,
            text="Meeting Assistant AI",
            font=("SF Pro Display", 30, "bold")
        )
        title.pack(pady=20)

        self.meeting_title = ctk.CTkEntry(
            self,
            width=500,
            placeholder_text="Meeting Title"
        )
        self.meeting_title.pack(pady=10)

        self.organizer = ctk.CTkEntry(
            self,
            width=500,
            placeholder_text="Organizer"
        )
        self.organizer.pack(pady=10)

        self.participants = ctk.CTkTextbox(
            self,
            width=500,
            height=120
        )
        self.participants.pack(pady=10)

        self.status = ctk.CTkLabel(
            self,
            text="Status: Ready",
            font=("SF Pro Display", 18)
        )
        self.status.pack(pady=20)

        button_frame = ctk.CTkFrame(self)
        button_frame.pack(pady=20)

        self.start_btn = ctk.CTkButton(
            button_frame,
            text="🎤 Start Meeting",
            width=180,
            command=self.start_meeting
        )
        self.start_btn.grid(row=0, column=0, padx=10)

        self.stop_btn = ctk.CTkButton(
            button_frame,
            text="⏹ Stop Meeting",
            width=180,
            command=self.stop_meeting
        )
        self.stop_btn.grid(row=0, column=1, padx=10)

    def start_meeting(self):
        self.status.configure(text="Status: Recording...")

    def stop_meeting(self):
        self.status.configure(text="Status: Processing...")


if __name__ == "__main__":
    app = MeetingAssistantApp()
    app.mainloop()