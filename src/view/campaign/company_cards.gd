class_name CompanyCards
extends RefCounted
## Read-only cards on the campaign screen: the company's record and the
## notice that it has gone under.

const SHOWN := 6


## The record so far, newest first, once there's more than the last report.
static func record(list: Control, c: Campaign) -> void:
	if c.log.size() < 2:
		return
	var lines := c.log.slice(maxi(0, c.log.size() - SHOWN))
	lines.reverse()
	var card := UiKit.panel(list)
	UiKit.label(card, "Company record", 26)
	UiKit.label(card, "\n".join(lines), UiKit.SMALL)


static func bankrupt(list: Control, c: Campaign) -> void:
	var card := UiKit.panel(list)
	UiKit.label(card, "The company is bankrupt", 26).name = "Bankrupt"
	UiKit.label(card, "It's in too deep to take another contract or pay for repairs. After %d battle%s, %s is finished. Retire it below to start over." % [
			c.battles, "" if c.battles == 1 else "s", c.name], UiKit.SMALL)
