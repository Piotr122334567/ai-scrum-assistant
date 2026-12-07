# AI Scrum Assistant

AI Scrum Assistant to prototyp wieloagentowej aplikacji dla Project Managerów i Scrum Masterów. Użytkownik pracuje w przeglądarce, w interfejsie Streamlit. W realizacji zadania uczestniczy kilku agentów AI, w tym agent QA odpowiedzialny za ocenę jakości odpowiedzi.

Projekt powstał w ramach studiów podyplomowych z AI i uczenia maszynowego. Autorem jest Piotr Jodko.

## Uruchomienie na Windowsie

Do uruchomienia aplikacji potrzebujesz Pythona, połączenia z internetem i własnego klucza OpenAI API z dostępem do modelu używanego przez aplikację. Wywołania wykonane przy użyciu tego klucza są rozliczane na Twoim koncie API. Klucz możesz utworzyć w [panelu OpenAI API](https://platform.openai.com/api-keys).

1. Pobierz projekt i rozpakuj ZIP. Otwórz folder zawierający plik `requirements.txt`. W pasku adresu Eksploratora plików wpisz `powershell` i naciśnij Enter.
2. Utwórz osobne środowisko Pythona i zainstaluj biblioteki projektu. Wykonaj kolejno:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

3. W tym samym folderze utwórz plik o nazwie `.env`. Jeśli używasz Notatnika, przy zapisie wybierz typ **Wszystkie pliki**, aby uniknąć rozszerzenia `.txt`. Wstaw poniższą linię, zastępując przykładową wartość własnym kluczem. Zachowaj plik tylko na swoim komputerze.

   ```dotenv
   OPENAI_API_KEY=tu_wklej_wlasny_klucz
   ```

4. Uruchom aplikację. Poniższe polecenie zakłada, że główny plik Streamlit nazywa się `app.py`. Jeśli w Twojej kopii ma inną nazwę lub znajduje się w podfolderze, wpisz jego ścieżkę w miejscu `app.py`.

   ```powershell
   .\.venv\Scripts\python.exe -m streamlit run app.py
   ```

5. Otwórz w przeglądarce adres podany w terminalu jako **Local URL**. Pozostaw okno PowerShell otwarte na czas pracy. Aby zakończyć działanie aplikacji, naciśnij **Ctrl+C** w terminalu.

## Przykładowe zadanie

Do pierwszej próby możesz użyć fikcyjnej sytuacji ze sprintu:

> Do końca sprintu zostały trzy dni. Dwa zadania czekają na środowisko testowe, a termin jego udostępnienia jest nieznany. Jakie pytania warto zadać zespołowi na najbliższym Daily Scrum, żeby ocenić wpływ tej blokady na cel sprintu?

Sprawdź, czy odpowiedź odróżnia znane fakty od założeń i czy pomaga zespołowi ustalić kolejny krok.
