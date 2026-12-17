from tokens import *

class Lexer:
    def __init__(self, source):
        self.source = source
        self.tokens = []
        self.start_position = 0
        self.current_position = 0
        self.current_line = 1

    def add_token(self, token_type):
        self.tokens.append(Token(token_type=token_type, lexeme=self.source[self.start_position:self.current_position], line_number=self.current_line))

    def advance(self):
        ch = self.source[self.current_position]
        self.current_position = self.current_position + 1
        return ch

    def peek(self):
        if self.current_position >= len(self.source):
            return '\0'
        return self.source[self.current_position]

    def lookahead(self, n=1):
        if self.current_position >= len(self.source):
            return '\0'
        return self.source[self.current_position + n]

    def match(self, expected):
        if self.current_position >= len(self.source):
            return False
        if self.source[self.current_position] != expected:
            return False
        self.current_position = self.current_position + 1
        return True

    def handle_number(self):
        while self.peek().isdigit():
            self.advance()
        if self.peek() == '.' and self.lookahead().isdigit():
            self.advance()
            while self.peek().isdigit():
                self.advance()
            self.add_token(TOK_FLOAT)
        else:
            self.add_token(TOK_INTEGER)

    def handle_string(self, starting_quote):
        while self.peek() != starting_quote and not (self.current_position >= len(self.source)):
            self.advance()
        if self.current_position >= len(self.source):
            raise SyntaxError(f'[Line {self.current_line}] Unterminated string.')
        self.advance()
        self.add_token(TOK_STRING)

    def handle_identifier(self):
        while self.peek().isalnum() or self.peek() == '_':
            self.advance()
        self.add_token(TOK_IDENTIFIER)


    def tokenize(self):
        while self.current_position < len(self.source):
            self.start_position = self.current_position
            ch = self.advance()
            if ch == '\n': self.current_line = self.current_line + 1
            elif ch == '\t': pass
            elif ch == ' ': pass
            elif ch == '\r': pass
            elif ch == '#':
                while self.peek() != '\n' and not(self.current_position >= len(self.source)):
                    self.advance()
            elif ch == '(': self.add_token(TOK_LPAREN)
            elif ch == ')': self.add_token(TOK_RPAREN)
            elif ch == '{': self.add_token(TOK_LCURLY)
            elif ch == '}': self.add_token(TOK_RCURLY)
            elif ch == '[': self.add_token(TOK_LSQUAR)
            elif ch == ']': self.add_token(TOK_RSQUAR)
            elif ch == '.': self.add_token(TOK_DOT)
            elif ch == ',': self.add_token(TOK_COMMA)
            elif ch == '+': self.add_token(TOK_PLUS)
            elif ch == '-': self.add_token(TOK_MINUS)
            elif ch == '*': self.add_token(TOK_STAR)
            elif ch == '^': self.add_token(TOK_CARET)
            elif ch == '/': self.add_token(TOK_SLASH)
            elif ch == ';': self.add_token(TOK_SEMICOLON)
            elif ch == '?': self.add_token(TOK_QUESTION)
            elif ch == '%': self.add_token(TOK_MOD)
            elif ch == '=':
                if self.match('='):
                    self.add_token(TOK_EQ)
            elif ch == '~':
                self.add_token(TOK_NE if self.match('=') else TOK_NOT)
            elif ch == '<':
                self.add_token(TOK_LE if self.match('=') else TOK_LT)
            elif ch == '>':
                self.add_token(TOK_GE if self.match('=') else TOK_GT)
            elif ch == ':':
                self.add_token(TOK_ASSIGN if self.match('=') else TOK_COLON)
            elif ch == '"' or ch == '\'':
                self.handle_string(ch)
            elif ch.isdigit():
                self.handle_number()
            elif ch.isalpha() or ch == '_':
                self.handle_identifier()
        return self.tokens
            