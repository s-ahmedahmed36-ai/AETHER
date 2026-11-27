from pathlib import Path

path = Path("D:/AETHER/app.py")
code = path.read_text(encoding="utf-8")

anchor = '''                    st.info(
                        "This is a preliminary single-band pixel comparison. "
                        "Differences may reflect lighting, season, sensor, "
                        "noise or alignment rather than actual environmental change."
                    )
'''

addition = '''
                    if st.button("Generate Intelligence PDF Report"):
                        from io import BytesIO
                        from reportlab.lib.pagesizes import A4
                        from reportlab.platypus import (
                            SimpleDocTemplate, Paragraph, Spacer, Table,
                            TableStyle
                        )
                        from reportlab.lib import colors
                        from reportlab.lib.styles import getSampleStyleSheet

                        buffer = BytesIO()
                        doc = SimpleDocTemplate(
                            buffer,
                            pagesize=A4,
                            rightMargin=40,
                            leftMargin=40,
                            topMargin=40,
                            bottomMargin=40
                        )

                        styles = getSampleStyleSheet()
                        story = []

                        story.append(Paragraph(
                            "AETHER | Intelligence Report",
                            styles["Title"]
                        ))
                        story.append(Spacer(1, 16))

                        story.append(Paragraph(
                            "Experimental Satellite Change Detection",
                            styles["Heading2"]
                        ))
                        story.append(Spacer(1, 12))

                        report_data = [
                            ["Parameter", "Result"],
                            ["Older image", old_file.name],
                            ["Newer image", new_file.name],
                            ["Image dimensions", str(old_data.shape)],
                            ["Coordinate Reference System", str(old_crs)],
                            ["Valid pixels", str(int(valid.sum()))],
                            ["Difference pixels", str(int(change_mask.sum()))],
                            ["Experimental threshold", str(threshold)],
                            ["Relative difference", f"{change_percent:.2f}%"],
                            ["Compatibility", "Spatial alignment verified"]
                        ]

                        table = Table(
                            report_data,
                            colWidths=[190, 290]
                        )

                        table.setStyle(TableStyle([
                            ("BACKGROUND", (0,0), (-1,0),
                             colors.HexColor("#10253B")),
                            ("TEXTCOLOR", (0,0), (-1,0),
                             colors.white),
                            ("GRID", (0,0), (-1,-1), 0.5,
                             colors.grey),
                            ("BACKGROUND", (0,1), (-1,-1),
                             colors.whitesmoke),
                            ("PADDING", (0,0), (-1,-1), 8),
                            ("VALIGN", (0,0), (-1,-1), "MIDDLE")
                        ]))

                        story.append(table)
                        story.append(Spacer(1, 20))

                        story.append(Paragraph(
                            "Interpretation Limitations",
                            styles["Heading2"]
                        ))

                        story.append(Paragraph(
                            "This report presents an experimental single-band "
                            "pixel comparison. Pixel differences may arise from "
                            "seasonal conditions, illumination, sensor noise, "
                            "surface conditions, or residual image alignment "
                            "differences. The result is not a validated "
                            "environmental change classification.",
                            styles["BodyText"]
                        ))

                        story.append(Spacer(1, 16))

                        story.append(Paragraph(
                            "AETHER | AI & Geospatial Intelligence",
                            styles["Normal"]
                        ))

                        doc.build(story)
                        buffer.seek(0)

                        st.download_button(
                            "Download AETHER PDF Report",
                            data=buffer.getvalue(),
                            file_name="AETHER_Change_Detection_Report.pdf",
                            mime="application/pdf"
                        )
'''

if "Generate Intelligence PDF Report" in code:
    raise SystemExit("Report feature already exists.")

if anchor not in code:
    raise SystemExit("Insertion anchor not found. No changes made.")

code = code.replace(anchor, anchor + addition, 1)
path.write_text(code, encoding="utf-8")

print("PDF report feature added successfully.")
