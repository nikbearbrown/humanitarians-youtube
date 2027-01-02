# FACTCHECK — The Shortcut That Helps

Verified 2026-12-15 against the complete CVPR main paper, including figures/captions, tables, analysis and limitations, before generator, script or audio. Equation/dimensions page and evidence table were rendered and inspected. Claims report source experiments, not independent replication.

Primary: He, Zhang, Ren & Sun, *Deep Residual Learning for Image Recognition*, CVPR 2016, pp. 770–778. [Official published PDF](https://openaccess.thecvf.com/content_cvpr_2016/papers/He_Deep_Residual_Learning_CVPR_2016_paper.pdf). Archived sources/resnet-cvpr-2016.pdf/.txt. Use published pages, with PDF page in parentheses; the 2015 arXiv date is not the publication year spoken.

| Beat | Claim reaching narration/screen | Verdict | Primary locator |
|---|---|---|---|
| B00 | CVPR 2016 residual networks help train deeper image-recognition models. | SUPPORTED | p. 770 (PDF 1) abstract; official publication metadata. |
| B01 | A network passes representations through learned layers. | SUPPORTED / plain-language gloss | pp. 770–773 introduction, §3, architecture Fig. 3. Own schematic, not a literal layer count. |
| B02 | Deeper plain ImageNet networks had higher training error; this degradation was not simply overfitting. | SUPPORTED | p. 774 (PDF 5), Fig. 4 left and §4.1; p. 770 introduction. Deeper/shallower icons qualitative and illustrative, not invented training-error data. |
| B03 | An identity path preserves the input to the addition while another branch learns a residual correction. | SUPPORTED | p. 771 (PDF 2), Fig. 2 and text; p. 772 §3.1–3.2. Not a data shortcut or pruning. |
| B04 | y=x+F(x), where F is the learned residual branch; elementwise addition, same dimensions. | SUPPORTED | p. 772 (PDF 3), Eq. (1). Weight arguments suppressed for clarity. This is the sum BEFORE the following activation shown in original Fig. 2; caption says before activation. |
| B05 | At that sum, zero residual leaves input unchanged. | ARITHMETIC / source motivation | p. 772 §3.1 and Eq. (1): x+0=x. No numeric toy vectors or measured residual magnitudes. Do not claim the post-activation block is identity on arbitrary signed input. |
| B06 | The learned branch is still trained end to end; identity shortcut adds no learned parameters, though addition is performed. | SUPPORTED | p. 771 text; p. 772 §3.2. No claim that the entire network is frozen or inference skips all computation. |
| B07 | Input and correction dimensions must match; a learned projection can match dimensions and add parameters. | SUPPORTED | p. 772 Eq. (2) and §3.2; p. 773 §3.3; p. 775 projection comparison. Paper also permits zero-padding option A, recorded here; not every transition requires learned projection. Narration says can use a projection. No second MathTex formula needed. |
| B08 | 34-layer plain vs 34-layer ResNet option A: ImageNet validation top-1 error 28.54% vs 25.03%, 10-crop testing. Same depth/width and parameter count in this comparison. | SUPPORTED | p. 774 (PDF 5), Table 2/caption and §4.1; option A uses identity with zero padding for increased dimensions. No timing/hardware claim or percentage-point arithmetic. Lower error, not accuracy percentages. |
| B09 | Residual learning does not guarantee deeper always generalizes better; very deep CIFAR-10 case still overfit. | SUPPORTED | p. 777 (PDF 8), Exploring Over 1000 layers and Table 6 p. 776: deeper model had worse test result despite similar training error. No layer-count or error figures from that separate experiment shown. |
| B10 | Preserve an input route, learn the change; architecture can make optimization easier. | AUTHOR'S FRAMING | pp. 771–772 residual motivation; p. 774 experiments. Not a universal theorem or comparison with shortcut learning. |

Every number used: 2016 (publication); 34 layers, 28.54%, 25.03%, top-1 metric and 10-crop testing (p. 774 Table 2); zero residual (arithmetic x+0=x, p. 772). One identity branch plus one learned branch is an illustrative structure from Fig. 2. Equation is simplified Eq. (1), not a different architecture. All drawings are original Manim and labelled **illustrative**. Evidence bars are drawn from table values, not traced.

Cuts: competition ranks/152-layer headline, ensemble results, speed/memory claims, all numeric CIFAR results, explanations saying this is only vanishing gradients (p. 774 says healthy norms in plain baseline), guarantees for unlimited depth. Publication-version pages are used throughout.

Illustration note: B09 pixel-image/check symbols represent image fitting and testing; their grid resolution is illustrative and does not assert the CIFAR-10 input dimensions (p.777 §4.2 supports the qualitative train/test distinction).

B09 recalls the already explained residual sum y=x+F(x) (p.772 Eq.1, before activation) beside the easier-optimization caption, then the p.777 generalization caveat. It does not claim the residual mapping guarantees unseen-data accuracy. Native MathTex appears in both B04 and B09.
