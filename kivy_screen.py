from kivymd.app import MDApp
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.lang import Builder
from kivy.core.window import Window

Window.size = (400, 750)

class TestApp(MDApp):
    def build(self):
        global sm
        sm = ScreenManager()
        self.load_all_kv()                                 # 위젯 불러오기 - class 실행(2)
        self.load_all_screen()
        return self.mainscreen
    
    def load_all_kv(self):
        kv_screens = "kivy_screen.kv"
        self.mainscreen = Builder.load_file(kv_screens)
    
    def load_all_screen(self):
        sm.add_widget(TestScreen(name='test'))             # 위젯 추가 - class 실행(3)
        # 추가된 스크린 위젯의 id에 해당하는 아이템 연결
        self.mainscreen.get_screen('test').ids.test_img.source = ".\\assets\\images\\title.png"
        self.mainscreen.get_screen('test').ids.test_top.text = f"[font=KoPubBatangMedium]KivyMD 화면 테스트[/font]"
           
class TestScreen(Screen):
    
    def on_enter(self):
        self.test_display()
        
    def test_display(self):
        print("Call by on_enter method in TestScreen.")
    
if __name__ == '__main__':    
    TestApp().run()                                        # 화면 생성 - class 실행(1)
    