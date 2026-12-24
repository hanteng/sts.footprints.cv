## To Do 🚧未完成

## Current Issues

### 14 7 bablequarto over-rendering
```r
> # Check working directory
+ getwd()
+ 
+ # Remove generated output and caches
+ unlink("_site", recursive = TRUE)
+ unlink(".quarto", recursive = TRUE)
+ unlink("_freeze", recursive = TRUE)
+ 
+ # Rebuild multilingual website
+ babelquarto::render_website(
+   project_path = ".",
+   preview = FALSE
+ )
[1] "q:/__writing__/_blogs_/sts.footprints.cv"
[ 1/14] hypotheses\hypothesis-1.qmd
[ 2/14] hypotheses\hypothesis-1.zh-TW.qmd
[ 3/14] hypotheses\hypothesis-2.qmd
[ 4/14] hypotheses\hypothesis-2.zh-TW.qmd
[ 5/14] hypotheses\index.qmd
[ 6/14] hypotheses\index.zh-TW.qmd
[ 7/14] index.qmd
[ 8/14] index.zh-TW.qmd
[ 9/14] page-about.qmd
[10/14] page-about.zh-TW.qmd
[11/14] posts\reviews\index.qmd
[12/14] posts\reviews\index.zh-TW.qmd
[13/14] posts\signals\index.qmd
[14/14] Readme.md

Output created: _site\index.html

[1/7] hypotheses\hypothesis-1.qmd
[WARNING] Could not load translations for zh-TW
  translations/zh.yaml: 
[WARNING] The term Abstract has no translation defined.
[2/7] hypotheses\hypothesis-2.qmd
[WARNING] Could not load translations for zh-TW
  translations/zh.yaml: 
[WARNING] The term Abstract has no translation defined.
[3/7] hypotheses\index.qmd
[WARNING] Could not load translations for zh-TW
  translations/zh.yaml: 
[WARNING] The term Abstract has no translation defined.
[4/7] index.qmd
[WARNING] Could not load translations for zh-TW
  translations/zh.yaml: 
[WARNING] The term Abstract has no translation defined.
[5/7] page-about.qmd
[WARNING] Could not load translations for zh-TW
  translations/zh.yaml: 
[WARNING] The term Abstract has no translation defined.
[6/7] posts\reviews\index.qmd
[WARNING] Could not load translations for zh-TW
  translations/zh.yaml: 
[WARNING] The term Abstract has no translation defined.
[7/7] Readme.md
[WARNING] Could not load translations for zh-TW
  translations/zh.yaml: 
[WARNING] The term Abstract has no translation defined.

Output created: _site\index.html


## Extra Attempt

### hanteng/babelquarto instead
```r
> # Install pak if necessary
+ if (!requireNamespace("pak", quietly = TRUE)) {
+   install.packages("pak")
+ }
+ 
+ # Install your patched babelquarto fork
+ pak::pak("hanteng/babelquarto@main")
```

## Done

### babelquarto

#### Installation
```
install.packages(
  "babelquarto",
  repos = c(
    "https://ropensci.r-universe.dev",
    "https://cloud.r-project.org"
  )
)
```

#### Register languages 

Open R from your Quarto project's root directory.

First, register English as the main language:

```
babelquarto::register_main_language(
  main_language = "en"
)
```

Then register Traditional Chinese:

babelquarto::register_further_languages(
  further_languages = c("zh-TW")
)

These are the official functions intended for converting an existing Quarto project.