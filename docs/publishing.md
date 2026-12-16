# Publish on GitHub

1. Extract the delivery ZIP. Use the **bank-failure-watchlists** folder as the repository root. Keep the sibling **release-assets** folder outside the Git working tree.
2. Create an empty GitHub repository. To use Git locally, run the following from the repository root. Replace the remote URL with the repository you created.

```bash
git init -b main
git add .
git commit -m "Add bank failure watchlists research package"
git remote add origin https://github.com/OWNER/bank-failure-watchlists.git
git push -u origin main
```

3. Create a GitHub Release and attach `Bank_Failure_Watchlists_Updated_Results.zip` and `SHA256SUMS` from the sibling folder. The original results archive holds three prediction CSVs above the GitHub per-file Git limit. Keeping the full archive as a release asset also keeps the default clone small. [GitHub large-file documentation](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github).
4. Confirm the repository description, author details and code license with the project team before making the repository public. The citation record credits Rutwik using the name supplied with the project.

Suggested repository description

> Replication materials for a retrospective study of U.S. bank-failure early warning under fixed quarterly review capacity.
