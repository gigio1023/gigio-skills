# Emit block number and opening line. Keep other fenced examples opaque.
{
  sub(/\r$/, "")
  if (fence) {
    if (match($0, /^ *(~~~+|```+)/) && substr($0, RSTART + RLENGTH) ~ /^[ \t]*$/) {
      marker = substr($0, RSTART, RLENGTH)
      sub(/^ +/, "", marker)
      if (index(marker, fence) == 1) {
        if (output) close(output)
        output = fence = ""
        next
      }
    }
    if (output) {
      for (i = 0; i < indent && substr($0, 1, 1) == " "; i++) $0 = substr($0, 2)
      print > output
    }
    next
  }
  if (!match($0, /^ *(~~~+|```+)/)) next
  info = substr($0, RLENGTH + 1)
  fence = substr($0, 1, RLENGTH)
  sub(/^ +/, "", fence)
  indent = RLENGTH - length(fence)
  if (tolower(info) ~ /^[ \t]*mermaid([ \t]|$)/) {
    opening = NR
    print ++count, opening
    output = dir "/" count ".mmd"
    printf "%s", "" > output
  }
}
END {
  if (output) {
    print "MERMAID_EXTRACT_FAIL line=" opening " reason=unclosed_fence" > "/dev/stderr"
    exit 1
  }
}
