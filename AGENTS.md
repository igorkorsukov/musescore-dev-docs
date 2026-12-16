This is a repository with development documentation.  
Here you can find documentation on products - Muse framework, MuseScore Studio and Audacity. 

## Structure

* `root` - base documents
* `guidelines` - different guidelines
* `adr` - architecture decision records
* `projects` - documentation for projects (large tasks)

## Organization by Product 

* The `root` of each folder in the structure stores general documents related to all products.
* There may also be subfolders with product-specific documents: 
-- `mss` - for MuseScoreStudio
-- `au` - for Audacity

## Source code

There may be several modes of working with documentation

### Independent repository

Look for the code: 
* MuseScore Studio (MSS) - `../MuseScore` 
* Audacity (AU) - `../audacity` 
* Muse Framework (MF) - one of: 
-- `../muse_framework`
-- `../MuseScore/muse`
-- `../audacity/muse`

### Submodule in MuseScore

Look for the code: 
* MuseScore Studio (MSS) - `../` 
* Muse Framework (MF) - `../muse`
* Audacity (AU) - `../../audacity` 

### Submodule in Audacity

Look for the code: 
* Audacity (AU) - `../` 
* Muse Framework (MF) - `../muse`
* MuseScore Studio (MSS) - `../../MuseScore` 

