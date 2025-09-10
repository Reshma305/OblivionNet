class Redactor:
    def redact(self, text, entities):
        redacted = text
        for ent in entities:
            redacted = redacted.replace(ent["text"], "[REDACTED]")
        return redacted
