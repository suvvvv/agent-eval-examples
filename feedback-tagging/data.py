"""A small, synthetic gold set: 40 feedback items, each with its correct leaf themes, account and thread.
Themes are leaves of a two-level taxonomy, e.g. "Bug > Export crash". Accounts have annual contract value (ARR)."""
ARR = {"acme": 120_000, "globex": 80_000, "initech": 45_000, "umbrella": 300_000, "hooli": 60_000, "stark": 150_000}

def item(i, text, themes, account, thread=None, slice_=None):
    return {"id": i, "text": text, "themes": set(themes), "account": account, "thread": thread or i, "slice": slice_}

GOLD = [
    item(1, "Export to CSV crashes every time on large reports", ["Bug > Export crash"], "acme"),
    item(2, "CSV export crashed again, same as yesterday", ["Bug > Export crash"], "acme", thread=1, slice_="same thread"),
    item(3, "Export crashes when the report has more than 10k rows", ["Bug > Export crash"], "umbrella"),
    item(4, "Export no longer crashes after the update, thanks!", ["Praise > Fix landed"], "globex", slice_="negation"),
    item(5, "Please add an export to Google Sheets", ["Request > Sheets export"], "initech"),
    item(6, "Would love a Google Sheets export option", ["Request > Sheets export"], "hooli"),
    item(7, "We were charged twice this month", ["Billing > Double charge"], "stark"),
    item(8, "Invoice shows the wrong VAT number", ["Billing > Invoice error"], "globex"),
    item(9, "Invoice total is wrong and the export crashes", ["Billing > Invoice error", "Bug > Export crash"], "umbrella", slice_="multi-theme"),
    item(10, "Der Export stürzt bei großen Berichten ab", ["Bug > Export crash"], "stark", slice_="non-English"),
    item(11, "Dashboard loads slowly in the morning", ["Bug > Slow dashboard"], "acme"),
    item(12, "Dashboards take 30 seconds to load", ["Bug > Slow dashboard"], "hooli"),
    item(13, "We are evaluating other vendors because of the export bugs", ["Churn risk > Evaluating competitors", "Bug > Export crash"], "umbrella", slice_="multi-theme"),
    item(14, "Love the new filters", ["Praise > Filters"], "initech"),
    item(15, "Filters are great, saved us hours", ["Praise > Filters"], "acme"),
    item(16, "SSO login fails for new users", ["Bug > SSO login"], "stark"),
    item(17, "SSO works fine now", ["Praise > Fix landed"], "stark", slice_="negation"),
    item(18, "Need SAML support for Okta", ["Request > SAML"], "globex"),
    item(19, "Please add SAML", ["Request > SAML"], "umbrella"),
    item(20, "Pricing is too high for our team size", ["Churn risk > Pricing"], "hooli"),
] + [item(20 + k, f"Love the product, routine note {k}", ["Praise > General"], ["acme", "globex", "initech", "hooli"][k % 4]) for k in range(1, 21)]
