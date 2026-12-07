package dev.zieviox.promptpipe

// An Iske layout for an Android notification: the subset its template can show (the "#"
// title, the first "T" text line, up to three "@function" buttons). @DATA in a text is
// filled from data. Pure; KeepAlive builds the notification from it. NOT TESTED.
data class NotificationLayout(val title: String, val text: String, val actions: List<Pair<String, String>>)

fun notification_parse(layout: String, data: Map<String, String>): NotificationLayout {
    val fill = { s: String -> Regex("@([A-Z_]+)").replace(s) { data[it.groupValues[1]] ?: "" } }
    val lines = layout.lines().map { it.trim() }.filter { it.isNotEmpty() && !it.startsWith("//") }
    val title = lines.firstOrNull { it.startsWith("# ") }?.removePrefix("# ")?.trim() ?: ""
    val rows = lines.filter { it.startsWith("## ") }.map { it.removePrefix("## ").trim() }
    val text = rows.firstOrNull { it.endsWith(" T") }?.removeSuffix(" T") ?: ""
    val actions =
        rows.mapNotNull { Regex("^(.+?)\\s+@([a-z_]\\w*)$").find(it)?.destructured }
            .map { (label, fn) -> label to fn }
            .take(3)
    return NotificationLayout(fill(title), fill(text), actions)
}
