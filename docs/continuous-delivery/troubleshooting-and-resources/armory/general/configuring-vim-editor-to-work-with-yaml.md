---
title: "configuring-vim-editor-to-work-with-yaml"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/configuring-vim-editor-to-work-with-yaml.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## to go to command mode hit the Esc keyDirect link to heading(to-go-to-command-mode-hit-the-esc-key)

:set shiftwidth=2 tabstop=2 softtabstop=2 expandtab :retab

| [Previous Configuring Spinnaker to Use Internal Certificate Authorities](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/configuring-spinnaker-to-use-internal-certificate-authorities.md) | [Next Confirming Environment Logs and Environment Debugging ID with Armory Support](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/confirming-environment-logs-and-environment-debugging-id-with-armory-support.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

### IntroductionDirect link to heading(introduction)

Spinnaker configs are in YAML. It is best to set up VIM to auto-indent properly so that there are less syntax errors due to tab insertion and/or spacing problems.

### PrerequisitesDirect link to heading(prerequisites)

VIM

### InstructionsDirect link to heading(instructions)

### For files that end with .yaml or .ymlDirect link to heading(for-files-that-end-with-yaml-or-yml)

Create or update `~/.vimrc` file with the following: syntax enable filetype on autocmd FileType yaml,yml setlocal ts=2 sts=2 sw=2 expandtab indentkeys-=0\# indentkeys-=

### For arbitrary filesDirect link to heading(for-arbitrary-files)

The following comment can be added to the top of any file to let VIM know what configuration it should use `# vim: set shiftwidth=2 tabstop=2 softtabstop=2 expandtab:`

### Fix files that have a mix of tabs and spaces to all spacesDirect link to heading(fix-files-that-have-a-mix-of-tabs-and-spaces-to-all-spaces)

In VIM's command mode enter the following