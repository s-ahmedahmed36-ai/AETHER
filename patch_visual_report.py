from pathlib import Path

path = Path("D:/AETHER/app.py")
code = path.read_text(encoding="utf-8")

marker = "                        doc.build(buffer)"

addition = '''
                        story.append(Spacer(1, 20))
                        story.append(Paragraph(
                            "Visual Comparison",
                            styles["Heading2"]
                        ))

                        import matplotlib.pyplot as plt
                        from reportlab.platypus import Image as RLImage

                        visual_items = [
                            ("Older Image", old_data),
                            ("Newer Image", new_data),
                            ("Difference Visualization", normalized),
                            ("Experimental Change Mask",
                             change_mask.astype(np.float32))
                        ]

                        for visual_title, visual_data in visual_items:
                            img_buf = BytesIO()

                            fig, ax = plt.subplots(figsize=(6, 4))
                            ax.imshow(visual_data, cmap="gray")
                            ax.set_title(visual_title)
                            ax.axis("off")

                            fig.savefig(
                                img_buf,
                                format="png",
                                dpi=120,
                                bbox_inches="tight"
                            )

                            plt.close(fig)
                            img_buf.seek(0)

                            story.append(Paragraph(
                                visual_title,
                                styles["Heading3"]
                            ))

                            story.append(RLImage(
                                img_buf,
                                width=450,
                                height=300
                            ))

                            story.append(Spacer(1, 10))
'''

if "Visual Comparison" in code:
    raise SystemExit("Visual report section already exists.")

if marker not in code:
    raise SystemExit("Insertion marker not found. No changes made.")

code = code.replace(marker, addition + marker, 1)
path.write_text(code, encoding="utf-8")

print("Visual PDF report section added.")
