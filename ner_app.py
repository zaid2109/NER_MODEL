import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import spacy
import nltk
from nltk.corpus import wordnet
import json
from datetime import datetime
import threading
import re

class NERSynonymAntonymApp:
    def __init__(self, root):
        self.root = root
        self.root.title("NER with Synonyms & Antonyms Finder")
        self.root.geometry("1400x850")
        self.root.configure(bg="#1a1a2e")
        
        # Modern color scheme
        self.colors = {
            'bg_dark': '#1a1a2e',
            'bg_medium': '#16213e',
            'bg_light': '#0f3460',
            'accent': '#e94560',
            'accent_light': '#ff6b6b',
            'text_light': '#ffffff',
            'text_gray': '#a8a8a8',
            'success': '#00d9ff',
            'card_bg': '#252a4a',
            'input_bg': '#1e2749'
        }
        
        # Initialize NLP models
        self.nlp = None
        self.setup_models()
        
        # Modern gradient color scheme for entity types
        self.entity_colors = {
            'PERSON': '#ff6b9d',
            'ORG': '#4ecdc4',
            'GPE': '#95e1d3',
            'DATE': '#ffa07a',
            'TIME': '#dda0dd',
            'MONEY': '#f6e58d',
            'PERCENT': '#ff7979',
            'FACILITY': '#38ada9',
            'PRODUCT': '#ff6348',
            'EVENT': '#c56cf0',
            'WORK_OF_ART': '#ffbe76',
            'LAW': '#3867d6',
            'LANGUAGE': '#26de81',
            'LOC': '#fd79a8',
            'NORP': '#a29bfe',
            'CARDINAL': '#ffeaa7',
            'ORDINAL': '#74b9ff',
            'QUANTITY': '#fab1a0'
        }
        
        # Real-time analysis variables
        self.analysis_timer = None
        self.last_analyzed_text = ""
        
        self.create_widgets()
        
    def setup_models(self):
        """Initialize spaCy and NLTK models"""
        try:
            # Load spaCy model
            try:
                self.nlp = spacy.load("en_core_web_sm")
            except:
                messagebox.showwarning("Model Not Found", 
                    "spaCy model not found. Please run:\npython -m spacy download en_core_web_sm")
            
            # Download NLTK data
            try:
                nltk.data.find('corpora/wordnet')
            except LookupError:
                nltk.download('wordnet', quiet=True)
            
            try:
                nltk.data.find('corpora/omw-1.4')
            except LookupError:
                nltk.download('omw-1.4', quiet=True)
                
        except Exception as e:
            messagebox.showerror("Initialization Error", f"Error setting up models: {str(e)}")
    
    def create_widgets(self):
        """Create all GUI widgets"""
        # Modern Title with gradient effect
        title_frame = tk.Frame(self.root, bg=self.colors['bg_medium'], height=80)
        title_frame.pack(fill=tk.X, pady=(0, 15))
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(title_frame, text="🔍 Named Entity Recognition",
                              font=("Segoe UI", 24, "bold"), bg=self.colors['bg_medium'], 
                              fg=self.colors['text_light'])
        title_label.pack(pady=10)
        
        subtitle_label = tk.Label(title_frame, text="Real-time NLP Analysis with Synonyms & Antonyms",
                                 font=("Segoe UI", 11), bg=self.colors['bg_medium'], 
                                 fg=self.colors['text_gray'])
        subtitle_label.pack()
        
        # Main container with modern styling
        main_container = tk.Frame(self.root, bg=self.colors['bg_dark'])
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Left panel - Input with modern card design
        left_panel = tk.Frame(main_container, bg=self.colors['card_bg'], relief=tk.FLAT, borderwidth=0)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Input section with modern header
        input_header = tk.Frame(left_panel, bg=self.colors['card_bg'])
        input_header.pack(fill=tk.X, padx=15, pady=(15, 10))
        
        input_label = tk.Label(input_header, text="📝 Input Text", 
                              font=("Segoe UI", 14, "bold"),
                              bg=self.colors['card_bg'], fg=self.colors['text_light'])
        input_label.pack(side=tk.LEFT)
        
        input_hint = tk.Label(input_header, text="Type naturally, we'll handle the rest",
                             font=("Segoe UI", 9), bg=self.colors['card_bg'], 
                             fg=self.colors['text_gray'])
        input_hint.pack(side=tk.LEFT, padx=(10, 0))
        
        # Modern text input with custom styling
        text_frame = tk.Frame(left_panel, bg=self.colors['input_bg'], relief=tk.FLAT)
        text_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))
        
        self.input_text = scrolledtext.ScrolledText(text_frame, wrap=tk.WORD, height=12,
                                                    font=("Segoe UI", 11), relief=tk.FLAT,
                                                    bg=self.colors['input_bg'], 
                                                    fg=self.colors['text_light'],
                                                    insertbackground=self.colors['accent'],
                                                    selectbackground=self.colors['accent'],
                                                    selectforeground=self.colors['text_light'],
                                                    padx=15, pady=15, borderwidth=0)
        self.input_text.pack(fill=tk.BOTH, expand=True)
        self.input_text.insert(1.0, "Start typing here... Real-time NER will analyze as you type!\n\n"
                                   "Example: My name is Zaid and I work at Microsoft in New York.")
        
        # Bind real-time analysis to text changes
        self.input_text.bind('<KeyRelease>', self.on_text_change)
        
        # Modern button frame with gradient-style buttons
        button_frame = tk.Frame(left_panel, bg=self.colors['card_bg'])
        button_frame.pack(fill=tk.X, padx=15, pady=(0, 15))
        
        self.analyze_btn = tk.Button(button_frame, text="🔍 Analyze Now", command=self.analyze_text,
                                     font=("Segoe UI", 10, "bold"), bg=self.colors['accent'], 
                                     fg=self.colors['text_light'],
                                     relief=tk.FLAT, padx=25, pady=10, cursor="hand2",
                                     activebackground=self.colors['accent_light'],
                                     activeforeground=self.colors['text_light'],
                                     borderwidth=0)
        self.analyze_btn.pack(side=tk.LEFT, padx=(0, 8))
        
        self.clear_btn = tk.Button(button_frame, text="🗑️ Clear", command=self.clear_all,
                                   font=("Segoe UI", 10), bg=self.colors['bg_light'], 
                                   fg=self.colors['text_light'],
                                   relief=tk.FLAT, padx=25, pady=10, cursor="hand2",
                                   activebackground="#1a4d7a",
                                   activeforeground=self.colors['text_light'],
                                   borderwidth=0)
        self.clear_btn.pack(side=tk.LEFT, padx=8)
        
        self.export_btn = tk.Button(button_frame, text="💾 Export", command=self.export_results,
                                    font=("Segoe UI", 10), bg=self.colors['success'], 
                                    fg=self.colors['bg_dark'],
                                    relief=tk.FLAT, padx=25, pady=10, cursor="hand2",
                                    activebackground="#00b8d4",
                                    activeforeground=self.colors['bg_dark'],
                                    borderwidth=0)
        self.export_btn.pack(side=tk.LEFT, padx=8)
        
        # Right panel - Results with modern card design
        right_panel = tk.Frame(main_container, bg=self.colors['card_bg'], relief=tk.FLAT, borderwidth=0)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))
        
        # Modern styled notebook for tabs
        style = ttk.Style()
        style.theme_use('default')
        style.configure('Modern.TNotebook', background=self.colors['card_bg'], borderwidth=0)
        style.configure('Modern.TNotebook.Tab', 
                       background=self.colors['bg_light'],
                       foreground=self.colors['text_light'],
                       padding=[20, 10],
                       font=('Segoe UI', 10, 'bold'))
        style.map('Modern.TNotebook.Tab',
                 background=[('selected', self.colors['accent'])],
                 foreground=[('selected', self.colors['text_light'])])
        
        self.notebook = ttk.Notebook(right_panel, style='Modern.TNotebook')
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Tab 1: Named Entities with modern styling
        entities_frame = tk.Frame(self.notebook, bg=self.colors['input_bg'])
        self.notebook.add(entities_frame, text="📋 Entities")
        
        entities_header = tk.Frame(entities_frame, bg=self.colors['input_bg'])
        entities_header.pack(fill=tk.X, padx=15, pady=(15, 10))
        
        entities_label = tk.Label(entities_header, text="Detected Entities & Words", 
                                 font=("Segoe UI", 12, "bold"), 
                                 bg=self.colors['input_bg'],
                                 fg=self.colors['text_light'])
        entities_label.pack(side=tk.LEFT)
        
        entities_hint = tk.Label(entities_header, text="Click any word for synonyms",
                                font=("Segoe UI", 9, "italic"),
                                bg=self.colors['input_bg'],
                                fg=self.colors['text_gray'])
        entities_hint.pack(side=tk.LEFT, padx=(10, 0))
        
        self.entity_count_label = tk.Label(entities_header, text="0 found",
                                          font=("Segoe UI", 10),
                                          bg=self.colors['accent'],
                                          fg=self.colors['text_light'],
                                          padx=10, pady=3)
        self.entity_count_label.pack(side=tk.RIGHT)
        
        # Modern treeview for entities
        tree_frame = tk.Frame(entities_frame, bg=self.colors['input_bg'])
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))
        
        tree_scroll = tk.Scrollbar(tree_frame, bg=self.colors['bg_light'])
        tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Style the treeview
        style.configure('Modern.Treeview',
                       background=self.colors['bg_medium'],
                       foreground=self.colors['text_light'],
                       fieldbackground=self.colors['bg_medium'],
                       borderwidth=0,
                       font=('Segoe UI', 10))
        style.configure('Modern.Treeview.Heading',
                       background=self.colors['bg_light'],
                       foreground=self.colors['text_light'],
                       borderwidth=0,
                       font=('Segoe UI', 10, 'bold'))
        style.map('Modern.Treeview',
                 background=[('selected', self.colors['accent'])],
                 foreground=[('selected', self.colors['text_light'])])
        
        self.entities_tree = ttk.Treeview(tree_frame, columns=("Entity", "Type", "Description"),
                                         show="headings", yscrollcommand=tree_scroll.set,
                                         style='Modern.Treeview')
        self.entities_tree.heading("Entity", text="Entity")
        self.entities_tree.heading("Type", text="Type")
        self.entities_tree.heading("Description", text="Description")
        self.entities_tree.column("Entity", width=150)
        self.entities_tree.column("Type", width=100)
        self.entities_tree.column("Description", width=300)
        self.entities_tree.pack(fill=tk.BOTH, expand=True)
        tree_scroll.config(command=self.entities_tree.yview)
        
        # Tab 2: Synonyms with modern styling
        synonyms_frame = tk.Frame(self.notebook, bg=self.colors['input_bg'])
        self.notebook.add(synonyms_frame, text="🔄 Synonyms")
        
        syn_label = tk.Label(synonyms_frame, text="💡 Click any entity to discover synonyms",
                            font=("Segoe UI", 10, "italic"), 
                            bg=self.colors['input_bg'], 
                            fg=self.colors['text_gray'])
        syn_label.pack(pady=15)
        
        self.synonyms_text = scrolledtext.ScrolledText(synonyms_frame, wrap=tk.WORD,
                                                       font=("Segoe UI", 10), 
                                                       bg=self.colors['bg_medium'],
                                                       fg=self.colors['text_light'],
                                                       insertbackground=self.colors['accent'],
                                                       selectbackground=self.colors['accent'],
                                                       relief=tk.FLAT, padx=15, pady=15,
                                                       borderwidth=0)
        self.synonyms_text.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))
        
        # Tab 3: Antonyms with modern styling
        antonyms_frame = tk.Frame(self.notebook, bg=self.colors['input_bg'])
        self.notebook.add(antonyms_frame, text="↔️ Antonyms")
        
        ant_label = tk.Label(antonyms_frame, text="💡 Click any entity to discover antonyms",
                            font=("Segoe UI", 10, "italic"), 
                            bg=self.colors['input_bg'], 
                            fg=self.colors['text_gray'])
        ant_label.pack(pady=15)
        
        self.antonyms_text = scrolledtext.ScrolledText(antonyms_frame, wrap=tk.WORD,
                                                       font=("Segoe UI", 10), 
                                                       bg=self.colors['bg_medium'],
                                                       fg=self.colors['text_light'],
                                                       insertbackground=self.colors['accent'],
                                                       selectbackground=self.colors['accent'],
                                                       relief=tk.FLAT, padx=15, pady=15,
                                                       borderwidth=0)
        self.antonyms_text.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))
        
        # Bind tree selection event
        self.entities_tree.bind('<<TreeviewSelect>>', self.on_entity_select)
        
        # Modern status bar
        self.status_bar = tk.Label(self.root, text="⚡ Ready - Start typing to analyze", 
                                  bd=0, relief=tk.FLAT,
                                  anchor=tk.W, bg=self.colors['bg_medium'], 
                                  fg=self.colors['text_gray'],
                                  font=("Segoe UI", 9), padx=20, pady=8)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Store results
        self.current_results = {}
        
        # Modern real-time mode toggle
        realtime_frame = tk.Frame(left_panel, bg=self.colors['card_bg'])
        realtime_frame.pack(fill=tk.X, padx=15, pady=(0, 15))
        
        self.realtime_var = tk.BooleanVar(value=True)
        realtime_check = tk.Checkbutton(realtime_frame, 
                                       text="⚡ Real-time Analysis (Auto-analyze as you type)",
                                       variable=self.realtime_var, 
                                       font=("Segoe UI", 10),
                                       bg=self.colors['card_bg'], 
                                       fg=self.colors['success'], 
                                       selectcolor=self.colors['bg_light'],
                                       activebackground=self.colors['card_bg'], 
                                       activeforeground=self.colors['success'],
                                       borderwidth=0, highlightthickness=0)
        realtime_check.pack(side=tk.LEFT)
    
    def _get_pos_description(self, pos):
        """Get description for part of speech"""
        descriptions = {
            'NOUN': 'Common noun (person, place, thing)',
            'ADJ': 'Adjective (describes qualities)',
            'VERB': 'Verb (action or state)',
            'ADV': 'Adverb (modifies verb/adjective)'
        }
        return descriptions.get(pos, pos)
    
    def _smart_capitalize(self, text):
        """Smart capitalization for better NER detection"""
        # Capitalize first letter of sentences
        text = '. '.join(s.capitalize() for s in text.split('. '))
        
        # Capitalize after common name indicators
        patterns = [
            (r'\bmy name is (\w+)', lambda m: f"my name is {m.group(1).capitalize()}"),
            (r'\bi am (\w+)', lambda m: f"I am {m.group(1).capitalize()}"),
            (r'\bcalled (\w+)', lambda m: f"called {m.group(1).capitalize()}"),
            (r'\bwork at (\w+)', lambda m: f"work at {m.group(1).capitalize()}"),
            (r'\bworks at (\w+)', lambda m: f"works at {m.group(1).capitalize()}"),
            (r'\bin ([a-z]+)(?=\s|$|,|\.)', lambda m: f"in {m.group(1).capitalize()}"),
            (r'\bfrom ([a-z]+)(?=\s|$|,|\.)', lambda m: f"from {m.group(1).capitalize()}"),
            (r'\bat ([a-z]+)(?=\s|$|,|\.)', lambda m: f"at {m.group(1).capitalize()}"),
        ]
        
        for pattern, replacement in patterns:
            text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
        
        return text
    
    def on_text_change(self, event=None):
        """Handle text changes for real-time analysis"""
        if not self.realtime_var.get():
            return
        
        # Cancel previous timer if exists
        if self.analysis_timer:
            self.root.after_cancel(self.analysis_timer)
        
        # Schedule analysis after 1 second of no typing
        self.analysis_timer = self.root.after(1000, self.analyze_text_realtime)
    
    def analyze_text_realtime(self):
        """Perform real-time analysis without popup messages"""
        text = self.input_text.get(1.0, tk.END).strip()
        
        # Don't analyze if text is empty or hasn't changed
        if not text or text == self.last_analyzed_text:
            return
        
        if not self.nlp:
            return
        
        self.last_analyzed_text = text
        self.status_bar.config(text="Analyzing...")
        
        # Run analysis in separate thread
        thread = threading.Thread(target=self._perform_analysis, args=(text, True))
        thread.start()
    
    def analyze_text(self):
        """Perform NER analysis on input text (manual button click)"""
        if not self.nlp:
            messagebox.showerror("Error", "spaCy model not loaded. Please install it first.")
            return
        
        text = self.input_text.get(1.0, tk.END).strip()
        if not text:
            messagebox.showwarning("Warning", "Please enter some text to analyze.")
            return
        
        self.status_bar.config(text="Analyzing text...")
        self.analyze_btn.config(state=tk.DISABLED)
        
        # Run analysis in separate thread
        thread = threading.Thread(target=self._perform_analysis, args=(text, False))
        thread.start()
    
    def _perform_analysis(self, text, is_realtime=False):
        """Perform the actual NER analysis"""
        try:
            # Process text with spaCy (original text)
            doc = self.nlp(text)
            
            # Extract entities from original text
            entities = []
            for ent in doc.ents:
                entities.append({
                    'text': ent.text,
                    'label': ent.label_,
                    'description': spacy.explain(ent.label_) or "N/A"
                })
            
            # Also extract interesting words (nouns, adjectives, verbs, adverbs)
            interesting_pos = {'NOUN', 'ADJ', 'VERB', 'ADV'}
            for token in doc:
                if token.pos_ in interesting_pos and len(token.text) > 2 and token.is_alpha:
                    # Check if not already in entities
                    if not any(token.text.lower() in ent['text'].lower() for ent in entities):
                        entities.append({
                            'text': token.text,
                            'label': f'{token.pos_}',
                            'description': f'{token.pos_} - {self._get_pos_description(token.pos_)}'
                        })
            
            # If still no entities found and text is lowercase, try with capitalized version
            if len([e for e in entities if e['label'] not in ['NOUN', 'ADJ', 'VERB', 'ADV']]) == 0 and text.islower():
                # Capitalize first letter of each sentence and after common patterns
                capitalized_text = self._smart_capitalize(text)
                doc_cap = self.nlp(capitalized_text)
                
                for ent in doc_cap.ents:
                    entities.append({
                        'text': ent.text,
                        'label': ent.label_,
                        'description': spacy.explain(ent.label_) or "N/A"
                    })
            
            self.current_results = {
                'entities': entities,
                'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            # Update UI in main thread
            self.root.after(0, lambda: self._update_results(is_realtime))
            
        except Exception as e:
            if not is_realtime:
                self.root.after(0, lambda: messagebox.showerror("Error", f"Analysis failed: {str(e)}"))
            self.root.after(0, lambda: self.analyze_btn.config(state=tk.NORMAL))
            self.root.after(0, lambda: self.status_bar.config(text="Error occurred"))
    
    def _update_results(self, is_realtime=False):
        """Update UI with analysis results"""
        # Clear previous results
        for item in self.entities_tree.get_children():
            self.entities_tree.delete(item)
        
        # Populate entities tree
        entities = self.current_results.get('entities', [])
        for ent in entities:
            self.entities_tree.insert('', tk.END, values=(ent['text'], ent['label'], ent['description']))
        
        # Update entity count badge
        if entities:
            named_entities = len([e for e in entities if e['label'] not in ['NOUN', 'ADJ', 'VERB', 'ADV']])
            word_entities = len([e for e in entities if e['label'] in ['NOUN', 'ADJ', 'VERB', 'ADV']])
            
            if named_entities > 0:
                self.status_bar.config(text=f"✓ Found {named_entities} named entities + {word_entities} words")
            else:
                self.status_bar.config(text=f"✓ Found {word_entities} words - Click any for synonyms")
            
            self.entity_count_label.config(text=f"{len(entities)} found")
        else:
            self.status_bar.config(text="No entities detected - Keep typing...")
            self.entity_count_label.config(text="0 found")
        
        self.analyze_btn.config(state=tk.NORMAL)
        
        # Only show popup for manual analysis
        if not is_realtime:
            if entities:
                messagebox.showinfo("Success", f"Analysis complete! Found {len(entities)} named entities.")
            else:
                messagebox.showinfo("Info", "No named entities found in the text.")
    
    def on_entity_select(self, event):
        """Handle entity selection to show synonyms and antonyms"""
        selection = self.entities_tree.selection()
        if not selection:
            return
        
        item = self.entities_tree.item(selection[0])
        entity_text = item['values'][0]
        
        # Find synonyms and antonyms
        self.find_synonyms_antonyms(entity_text)
    
    def find_synonyms_antonyms(self, word):
        """Find synonyms and antonyms for a word using WordNet"""
        # Clear previous results
        self.synonyms_text.delete(1.0, tk.END)
        self.antonyms_text.delete(1.0, tk.END)
        
        # Try to extract meaningful words from multi-word entities
        words_to_try = [word]
        if ' ' in word:
            # Split and try individual words (excluding common words)
            common_words = {'the', 'a', 'an', 'of', 'in', 'at', 'to', 'for', 'with', 'on', 'by'}
            individual_words = [w for w in word.split() if w.lower() not in common_words]
            words_to_try.extend(individual_words)
        
        # Also try lowercase version
        words_to_try.append(word.lower())
        
        # Try to find synsets for any of the words
        all_synsets = []
        found_word = None
        for try_word in words_to_try:
            synsets = wordnet.synsets(try_word)
            if synsets:
                all_synsets = synsets
                found_word = try_word
                break
        
        if not all_synsets:
            # Show helpful message with entity type context
            self.synonyms_text.insert(1.0, f"📝 Analyzing: '{word}'\n\n", "title")
            self.synonyms_text.insert(tk.END, "No synonyms found in WordNet.\n\n", "subtitle")
            self.synonyms_text.insert(tk.END, "💡 This might be because:\n")
            self.synonyms_text.insert(tk.END, "• It's a proper noun (names, places, organizations)\n")
            self.synonyms_text.insert(tk.END, "• It's not in the WordNet database\n")
            self.synonyms_text.insert(tk.END, "• Try common words like: work, live, big, small, happy, sad\n\n")
            self.synonyms_text.insert(tk.END, "✨ Try typing words like:\n")
            self.synonyms_text.insert(tk.END, "• 'I am happy' → click 'happy'\n")
            self.synonyms_text.insert(tk.END, "• 'big company' → click 'big'\n")
            self.synonyms_text.insert(tk.END, "• 'fast car' → click 'fast'\n")
            
            self.antonyms_text.insert(1.0, f"📝 Analyzing: '{word}'\n\n", "title")
            self.antonyms_text.insert(tk.END, "No antonyms found in WordNet.\n\n", "subtitle")
            self.antonyms_text.insert(tk.END, "💡 Proper nouns typically don't have antonyms.\n")
            self.antonyms_text.insert(tk.END, "Try adjectives like: good, bad, hot, cold, fast, slow")
            
            # Configure tags
            self.synonyms_text.tag_config("title", font=("Segoe UI", 13, "bold"), 
                                         foreground=self.colors['accent'])
            self.synonyms_text.tag_config("subtitle", font=("Segoe UI", 11, "bold"), 
                                         foreground=self.colors['text_gray'])
            self.antonyms_text.tag_config("title", font=("Segoe UI", 13, "bold"),
                                         foreground=self.colors['accent'])
            self.antonyms_text.tag_config("subtitle", font=("Segoe UI", 11, "bold"),
                                         foreground=self.colors['text_gray'])
            return
        
        # Collect synonyms and antonyms
        synonyms = set()
        antonyms = set()
        
        for syn in all_synsets:
            for lemma in syn.lemmas():
                # Add synonyms
                if lemma.name().lower() != found_word.lower():
                    synonyms.add(lemma.name().replace('_', ' '))
                
                # Add antonyms
                for ant in lemma.antonyms():
                    antonyms.add(ant.name().replace('_', ' '))
        
        # Display synonyms
        self.synonyms_text.insert(1.0, f"🔍 Synonyms for '{found_word}':\n\n", "title")
        if synonyms:
            self.synonyms_text.insert(tk.END, f"Found {len(synonyms)} synonyms:\n\n", "subtitle")
            for i, syn in enumerate(sorted(synonyms)[:20], 1):  # Show top 20
                self.synonyms_text.insert(tk.END, f"  {i}. {syn}\n")
            if len(synonyms) > 20:
                self.synonyms_text.insert(tk.END, f"\n... and {len(synonyms) - 20} more")
        else:
            self.synonyms_text.insert(tk.END, "No synonyms found for this word.")
        
        # Add definitions
        self.synonyms_text.insert(tk.END, f"\n\n📖 Definitions:\n", "title")
        for i, syn in enumerate(all_synsets[:3], 1):  # Show top 3 definitions
            self.synonyms_text.insert(tk.END, f"{i}. {syn.definition()}\n")
            # Add example if available
            if syn.examples():
                self.synonyms_text.insert(tk.END, f"   Example: \"{syn.examples()[0]}\"\n")
        
        # Display antonyms
        self.antonyms_text.insert(1.0, f"🔍 Antonyms for '{found_word}':\n\n", "title")
        if antonyms:
            self.antonyms_text.insert(tk.END, f"Found {len(antonyms)} antonyms:\n\n", "subtitle")
            for i, ant in enumerate(sorted(antonyms), 1):
                self.antonyms_text.insert(tk.END, f"  {i}. {ant}\n")
        else:
            self.antonyms_text.insert(tk.END, "No antonyms found for this word.\n\n")
            self.antonyms_text.insert(tk.END, "💡 Tip: Antonyms are typically found for:\n")
            self.antonyms_text.insert(tk.END, "• Adjectives (good ↔ bad, hot ↔ cold)\n")
            self.antonyms_text.insert(tk.END, "• Some verbs (love ↔ hate, increase ↔ decrease)\n")
            self.antonyms_text.insert(tk.END, "• Some adverbs (quickly ↔ slowly)")
        
        # Configure tags with modern styling
        self.synonyms_text.tag_config("title", font=("Segoe UI", 13, "bold"), 
                                     foreground=self.colors['accent'])
        self.synonyms_text.tag_config("subtitle", font=("Segoe UI", 10, "bold"), 
                                     foreground=self.colors['success'])
        self.antonyms_text.tag_config("title", font=("Segoe UI", 13, "bold"),
                                     foreground=self.colors['accent'])
        self.antonyms_text.tag_config("subtitle", font=("Segoe UI", 10, "bold"),
                                     foreground=self.colors['success'])
    
    def clear_all(self):
        """Clear all inputs and results"""
        self.input_text.delete(1.0, tk.END)
        self.synonyms_text.delete(1.0, tk.END)
        self.antonyms_text.delete(1.0, tk.END)
        for item in self.entities_tree.get_children():
            self.entities_tree.delete(item)
        self.current_results = {}
        self.status_bar.config(text="Cleared")
    
    def export_results(self):
        """Export results to JSON file"""
        if not self.current_results:
            messagebox.showwarning("Warning", "No results to export. Please analyze text first.")
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
            initialfile=f"ner_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        )
        
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    json.dump(self.current_results, f, indent=2, ensure_ascii=False)
                messagebox.showinfo("Success", f"Results exported to:\n{file_path}")
                self.status_bar.config(text=f"Exported to {file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to export: {str(e)}")


def main():
    root = tk.Tk()
    app = NERSynonymAntonymApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
