import csv
import glob
import os
import re


def clean_url(url):
    return url.strip() if isinstance(url, str) else ""


def tidy_link(url):
    """Drop tracking parameters from social and video links.

    LinkedIn share links carry the sharing member's token (rcm=) and utm_*
    tags, and X/Twitter links carry s=/t= share tags; none are needed to open
    the post.  For YouTube only the video id (v=) is kept.
    """
    from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode
    parts = urlsplit(url)
    host = parts.netloc.lower()
    if any(h in host for h in ("linkedin.com", "twitter.com", "x.com")):
        return urlunsplit((parts.scheme, parts.netloc, parts.path, "", ""))
    if "youtube.com" in host:
        keep = [(k, v) for k, v in parse_qsl(parts.query) if k in ("v", "t")]
        return urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(keep), ""))
    return url


def get_social_icon(url):
    if "linkedin.com" in url:
        return "\\faLinkedin"
    elif "twitter.com" in url or "x.com" in url:
        return "\\faTwitter"
    elif "youtube.com" in url:
        return "\\faVideo"
    else:
        return "\\faGithub"


# Get the directory of the script
script_dir = os.path.dirname(os.path.abspath(__file__))
# Go up one level to the root directory
root_dir = os.path.dirname(script_dir)
# Path to the CSV file
csv_path = os.path.join(root_dir, "AC-bo-hackathon-2024.csv")

# Load the CSV file
table_content = ""
unique_projects = set()


def project_page_repos():
    """Map project number -> GitHub URL from each project page's front matter.

    The project pages are maintained by hand and were corrected during the
    revision (Referee 4, minor 13a/b); the spreadsheet is a registration-time
    snapshot.  Where a page names a repository, it wins.  Example: the
    spreadsheet row for project 15 pointed at project 13's repository.
    """
    repos = {}
    for path in glob.glob(os.path.join(root_dir, "_projects", "project-*.md")):
        match = re.search(r"project-(\d+)", os.path.basename(path))
        if not match:
            continue
        with open(path, encoding="utf-8") as handle:
            text = handle.read()
        parts = text.split("---")
        front = parts[1] if text.startswith("---") and len(parts) > 2 else ""
        field = re.search(r"^github:\s*(\S+)\s*$", front, re.MULTILINE)
        if field:
            value = field.group(1).strip().strip("\"'")
            if value and not value.startswith("http"):
                value = "https://github.com/" + value
            repos[str(int(match.group(1)))] = value
    return repos


page_repos = project_page_repos()

# Projects whose repository is no longer available.  Table III says so in
# place of the GitHub link, and ESI Tables S2 and S3 (scripts/repo_status.py,
# scripts/esi_links_table.py) pick this text up from the table.  Project 22's
# repository was private or removed when checked in November 2026.
REPOSITORY_NO_LONGER_AVAILABLE = {"22"}
NO_LONGER_AVAILABLE_TEXT = "repository no longer available"

def project_sort_key(row):
    """Sort by numeric project number so the table is always ordered 1..N."""
    try:
        return (0, int(str(row.get("Project num", "")).strip()))
    except (TypeError, ValueError):
        return (1, str(row.get("Project num", "")))


try:
    with open(csv_path, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    # Sort by project number so appended rows appear in numeric order
    rows.sort(key=project_sort_key)

    # Iterate over each row in the CSV
    for row in rows:
            project_name = row["Project Name"]
            if project_name in unique_projects:
                continue  # Skip this row if the project name repeats

            unique_projects.add(project_name)
            project_num = row["Project num"]
            project_name_escaped = project_name.replace("&", "\\&").replace("Mutagenisis", "Mutagenesis")
            github_repo = page_repos.get(str(project_num).strip()) or clean_url(row["Github Repo"])
            social_media = tidy_link(clean_url(row["Link to Social Media Post"]))
            video_link = tidy_link(clean_url(row["Link to Video (if recorded)"]))

            links = []
            if str(project_num).strip() in REPOSITORY_NO_LONGER_AVAILABLE:
                links.append(NO_LONGER_AVAILABLE_TEXT)
            elif github_repo:
                links.append(f"\\href{{{github_repo}}}{{\\faGithub}}")
            if social_media:
                links.append(
                    f"\\href{{{social_media}}}{{{get_social_icon(social_media)}}}"
                )
            if video_link:
                links.append(f"\\href{{{video_link}}}{{\\faVideo}}")

            links_str = " \\, ".join(links)  # Separate links with a small space

            table_content += (
                f"{project_num} & {project_name_escaped} & {links_str} \\\\\n"
            )
except FileNotFoundError:
    table_content = "% CSV file not found at " + csv_path + "\n"
    table_content += "% Providing empty table to allow compilation\n"
    table_content += "% Please make sure the CSV file exists\n"
    table_content += "\\multicolumn{3}{c}{CSV data not available} \\\\\n"

print(table_content)
