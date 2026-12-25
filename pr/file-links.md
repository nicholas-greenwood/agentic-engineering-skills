## file links

- link key files where the description mentions them, as whole files. add line links only where they help review
- resolve the URL from `gh pr create` or `gh pr view --json url --jq .url`
- for a specified PR, pass its number or URL to `gh pr view`
- take exact `filename` values from `gh api --paginate "repos/<owner>/<repo>/pulls/<number>/files?per_page=100"`
- quote the endpoint because zsh expands `?`. use the listed paths even for renamed or deleted files
- compare the count with `gh pr view --json changedFiles --jq .changedFiles`. the API caps results at 3,000
- if incomplete, report the gap. link only listed files and leave other paths as code
- hash each path's UTF-8 bytes without URL encoding or a newline. pass each path as a quoted argument

```bash
pr_url=$(gh pr view --json url --jq .url)
node - "$pr_url" 'path/to/changed-file.ts' <<'JS'
const { createHash } = require('node:crypto');
const [prUrl, ...paths] = process.argv.slice(2);
for (const path of paths) {
  const fileId = createHash('sha256').update(path, 'utf8').digest('hex');
  console.log(`${path}\t${prUrl}/changes#diff-${fileId}`);
}
JS
```

- append `L<line>` for old lines or `R<line>` for new lines using actual diff line numbers
- ranges use `L<start>-L<end>` or `R<start>-R<end>`. refresh links if work resumes
