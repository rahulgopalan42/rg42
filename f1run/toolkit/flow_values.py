# Copy-paste values for the "F1 Follow-up" Power Automate flow (Mac / company Microsoft 365, no Legacy Outlook).
# The flow replies to each first email (Graph createReply -> PATCH recipients + body -> send), so the follow-up sits in the
# same thread with the first email quoted underneath. Imported by build_fu_flow.py.

SUBJECT = 'Exploring Formula 1 Team Partnership Opportunity'
S = 'margin:0;font-family:Calibri,Arial,sans-serif;font-size:12pt;line-height:150%;color:#000000'   # same look as the first emails

# ---- pieces -------------------------------------------------------------------------------------------------------------
P = "trim(replace(string(first(body('F1_emails_sent'))?['bodyPreview']), decodeUriComponent('%C2%A0'), ' '))"
G = f"first(split({P}, ','))"
NAME = f"if(and(startsWith({P}, 'Hi '), less(length({G}), 40)), trim(substring({G}, 3, sub(length({G}), 3))), 'there')"
TO = "if(contains(triggerBody()?['text_1'], '@'), trim(triggerBody()?['text_1']), trim(item()))"
C = "string(body('Make_reply')?['body']?['content'])"
R = f"last(split({C}, '<body'))"


def para(t):
    return f'<p style="{S}">{t}</p>'


BLANK = para('&nbsp;')
H = ("concat('" + f'<p style="{S}">Hi ' + "', outputs('First_name'), '" + ',</p>' + BLANK
     + para('Just wanted to check in on my previous email. Keen to hear your thoughts and understand whether Formula 1 could be of interest as part of your wider marketing and commercial strategy.')
     + BLANK + para('Happy to arrange a quick call if it&#39;s something you&#39;d be open to exploring.')
     + BLANK + para('Best,') + para('Rahul') + BLANK + "')")
NEWBODY = (f"concat(first(split({C}, '<body')), '<body', first(split({R}, '>')), '>', {H}, "
           f"substring({R}, add(indexOf({R}, '>'), 1), sub(length({R}), add(indexOf({R}, '>'), 1))))")
GRAPH = 'https://graph.microsoft.com/v1.0/me/messages/'

V = {
    '1': "split(replace(replace(replace(replace(replace(triggerBody()?['text'], ' ', ';'), ',', ';'), decodeUriComponent('%09'), ';'), decodeUriComponent('%0A'), ';'), decodeUriComponent('%0D'), ';'), ';')",
    '2': "contains(item(), '@')",
    '3': "body('Clean_list')",
    '4': "concat('to:', trim(item()))",
    '5': "body('Sent_to_them')?['value']",
    '6': "contains(toLower(string(item()?['subject'])), 'exploring formula 1 team partnership')",
    '7': "concat('from:', trim(item()))",
    '8': "body('Their_emails')?['value']",
    '9': "or(" + ', '.join(f"{f}(toLower(string(item()?['subject'])), '{t}')" for f, t in (
        ('startsWith', 'automatic reply'), ('startsWith', 'auto:'), ('contains', 'out of office'),
        ('contains', 'undeliverable'), ('contains', 'delivery status'))) + ")",
    '10': "and(equals(length(body('F1_emails_sent')), 1), equals(length(body('Real_replies')), 0))",
    '11': NAME,
    '12': f"concat('{GRAPH}', first(body('F1_emails_sent'))?['id'], '/createReply')",
    '13': NEWBODY,
    '14': f"concat('{GRAPH}', body('Make_reply')?['id'])",
    '15': ("string(setProperty(json(concat('{\"toRecipients\":[{\"emailAddress\":{\"address\":\"', " + TO
           + ", '\"}}]}')), 'body', setProperty(json('{\"contentType\":\"html\"}'), 'content', outputs('New_body'))))"),
    '16': f"concat('{GRAPH}', body('Make_reply')?['id'], '/send')",
    'B1': "first(body('F1_emails_sent'))?['id']",
    'B2': TO,
    'B3': H,
}


def check(expr):
    """Balanced brackets outside single-quoted strings ('' is an escaped quote inside a string)."""
    depth = {'(': 0, '[': 0}; close = {')': '(', ']': '['}; i = 0; q = False
    while i < len(expr):
        ch = expr[i]
        if q:
            if ch == "'":
                if i + 1 < len(expr) and expr[i + 1] == "'": i += 1
                else: q = False
        elif ch == "'": q = True
        elif ch in depth: depth[ch] += 1
        elif ch in close:
            depth[close[ch]] -= 1
            if depth[close[ch]] < 0: return f'extra {ch} at {i}'
        i += 1
    if q: return 'unclosed quote'
    if any(depth.values()): return f'unbalanced {depth}'
    return 'ok'


if __name__ == '__main__':
    for k, v in V.items():
        print(k, len(v), check(v))
