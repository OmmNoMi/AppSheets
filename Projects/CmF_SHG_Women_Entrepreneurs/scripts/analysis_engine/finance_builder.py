"""
Finance & Capital Sheet Builder for Survey Analysis Engine.
Generates Part A (Enterprise Activity x Capital Source Matrix),
Part B (Loan Usage Purpose x Capital Source Matrix - Amount in Rs), and
Part C (Distribution of Entrepreneurs Using Loan - Count of WE).
Strictly adheres to <= 300 lines per file policy.
"""

from typing import Dict, List, Set, Any
import pandas as pd
from openpyxl.utils import get_column_letter
from .data_evaluator import matches_activity, get_primary_activity
from .excel_styler import (
    font_head, font_subhead, font_bold, font_regular,
    fill_header, fill_subhead, fill_total, fill_highlight,
    border_cell, border_total, align_center, align_left, align_right,
    FMT_CURRENCY, FMT_INT, autofit_columns
)


def build_finance_sheet(
    ws,
    df_survey: pd.DataFrame,
    df_subsub: pd.DataFrame,
    schema
) -> None:
    """Builds the comprehensive Finance & Capital worksheet (Parts A, B, and C)."""
    ws.views.sheetView[0].showGridLines = True
    activities = schema.get_business_activities()
    capital_sources = schema.get_capital_sources()
    loan_usages = schema.get_loan_usages()
    df_eval = df_survey.copy()
    if 'PrimaryActivity' not in df_eval.columns:
        df_eval['PrimaryActivity'] = df_eval.apply(get_primary_activity, axis=1)

    dausa_ids = set(df_eval['ID'])
    df_subsub_dausa = df_subsub[df_subsub['Survey'].isin(dausa_ids)].copy()

    activity_map = {num: df_eval[df_eval['PrimaryActivity'].isin(codes)] for _, num, _, codes in activities}

    # Part A Top Headers (Row 1 & 2)
    for col_idx, text in [(4, "A"), (5, "B"), (6, "C")]:
        c = ws.cell(row=1, column=col_idx, value=text)
        c.font, c.fill, c.alignment = font_head, fill_header, align_center

    ws.cell(row=2, column=4, value="No. of enterprises").font = font_subhead
    ws.cell(row=2, column=5, value="Total funds invested").font = font_subhead
    ws.cell(row=2, column=6, value="Average funds invested").font = font_subhead
    for col_idx in [4, 5, 6]:
        ws.cell(row=2, column=col_idx).fill = fill_subhead
        ws.cell(row=2, column=col_idx).alignment = align_center

    ws.merge_cells("G2:T2")
    c_src = ws.cell(row=2, column=7, value="Total loan amount from different sources")
    c_src.font, c_src.fill, c_src.alignment = font_subhead, fill_subhead, align_center

    # Subheaders (Row 3)
    subheaders = [
        (1, "Sector"), (2, "#"), (3, "Business activities")
    ] + [(i, name) for i, (name, _) in enumerate(capital_sources, start=7)] + [(21, "Total business performance observations for current year (No.)")]

    for col_idx, text in subheaders:
        c = ws.cell(row=3, column=col_idx, value=text)
        c.font, c.fill, c.alignment, c.border = font_subhead, fill_subhead, align_center, border_cell

    for c in range(1, 22):
        ws.cell(row=2, column=c).border = border_cell

    cur_r = 4
    sector_ranges: Dict[str, List[int]] = {}
    subtotal_rows: List[int] = []

    for i, (sector, num, title, codes) in enumerate(activities):
        if sector not in sector_ranges:
            sector_ranges[sector] = []
        r_matches = activity_map[num]
        n_ent = len(r_matches)
        sids = set(r_matches['ID'])

        source_sums: List[float] = []
        tot_invested = 0.0
        for src_name, src_qg in capital_sources:
            sub = df_subsub_dausa[(df_subsub_dausa['Survey'].isin(sids)) & (df_subsub_dausa['Question_Group'] == src_qg)]
            nums = sub[sub['Question'].isin([
                'SubSubTable_CapitalArranged_FirstYear',
                'SubSubTable_CapitalArranged_MidYear',
                'SubSubTable_CapitalArranged_ThisYear'
            ])]['Answer_Number'].dropna()
            val = float(nums.sum())
            source_sums.append(val)
            tot_invested += val

        avg_invested = (tot_invested / n_ent) if n_ent > 0 else 0.0
        perf_sub = df_subsub_dausa[(df_subsub_dausa['Survey'].isin(sids)) & (df_subsub_dausa['Question_Group'].isin([
            'SubTable_BusinessChanges_AvSales', 'SubTable_BusinessChanges_AvIncome',
            'SubTable_BusinessChanges_Value', 'SubTable_BusinessChanges_Assets'
        ]))]
        pos_perf = perf_sub[(perf_sub['Question'] == 'SubSubTable_BusinessChanges_CurrentYear') & (perf_sub['Answer_Number'] > 0)]
        n_perf = len(pos_perf['Survey'].unique())

        ws.cell(row=cur_r, column=1, value=sector if not sector_ranges[sector] else "").font = font_bold
        ws.cell(row=cur_r, column=2, value=float(num)).font = font_regular
        ws.cell(row=cur_r, column=3, value=title).font = font_regular
        ws.cell(row=cur_r, column=4, value=n_ent).font = font_bold if n_ent > 0 else font_regular
        ws.cell(row=cur_r, column=5, value=tot_invested).font = font_bold if tot_invested > 0 else font_regular
        ws.cell(row=cur_r, column=6, value=avg_invested).font = font_regular

        ws.cell(row=cur_r, column=4).number_format = '#,##0'
        ws.cell(row=cur_r, column=5).number_format = FMT_CURRENCY
        ws.cell(row=cur_r, column=6).number_format = FMT_CURRENCY

        for c_idx, s_val in enumerate(source_sums, start=7):
            c_s = ws.cell(row=cur_r, column=c_idx, value=s_val)
            c_s.font = font_bold if s_val > 0 else font_regular
            c_s.number_format = FMT_CURRENCY

        c_p = ws.cell(row=cur_r, column=21, value=n_perf)
        c_p.font = font_bold if n_perf > 0 else font_regular
        c_p.number_format = '#,##0'

        for col_c in range(1, 22):
            ws.cell(row=cur_r, column=col_c).border = border_cell
            ws.cell(row=cur_r, column=col_c).alignment = align_center if col_c in [1, 2] else (align_left if col_c == 3 else align_right)

        sector_ranges[sector].append(cur_r)
        cur_r += 1

        is_last_in_sector = (i == len(activities) - 1) or (activities[i + 1][0] != sector)
        if is_last_in_sector:
            ws.cell(row=cur_r, column=1, value=f"{sector} TOTAL").font = font_bold
            ws.cell(row=cur_r, column=3, value=f"TOTAL {sector.upper()}").font = font_bold
            st_r, end_r = sector_ranges[sector][0], sector_ranges[sector][-1]

            ws.cell(row=cur_r, column=4, value=f"=SUM(D{st_r}:D{end_r})").font = font_bold
            ws.cell(row=cur_r, column=5, value=f"=SUM(E{st_r}:E{end_r})").font = font_bold
            ws.cell(row=cur_r, column=6, value=f"=IF(D{cur_r}>0, E{cur_r}/D{cur_r}, 0)").font = font_bold
            ws.cell(row=cur_r, column=4).number_format = '#,##0'
            ws.cell(row=cur_r, column=5).number_format = FMT_CURRENCY
            ws.cell(row=cur_r, column=6).number_format = FMT_CURRENCY

            for c_idx in range(7, 21):
                cl = get_column_letter(c_idx)
                c_c = ws.cell(row=cur_r, column=c_idx, value=f"=SUM({cl}{st_r}:{cl}{end_r})")
                c_c.font, c_c.number_format = font_bold, FMT_CURRENCY

            c_pu = ws.cell(row=cur_r, column=21, value=f"=SUM(U{st_r}:U{end_r})")
            c_pu.font, c_pu.number_format = font_bold, '#,##0'

            for col_c in range(1, 22):
                ws.cell(row=cur_r, column=col_c).fill = fill_total
                ws.cell(row=cur_r, column=col_c).border = border_cell
            subtotal_rows.append(cur_r)
            cur_r += 1

    # Grand Total Row for Part A (Row 36)
    ws.cell(row=cur_r, column=1, value="GRAND TOTAL").font = font_bold
    ws.cell(row=cur_r, column=3, value="OVERALL ENTERPRISE TOTAL").font = font_bold
    for c_idx in range(4, 22):
        cl = get_column_letter(c_idx)
        sum_str = "+".join([f"{cl}{sr}" for sr in subtotal_rows])
        c_gt = ws.cell(row=cur_r, column=c_idx, value=f"=IF(D{cur_r}>0, E{cur_r}/D{cur_r}, 0)" if c_idx == 6 else f"={sum_str}")
        c_gt.font = font_bold
        c_gt.number_format = FMT_CURRENCY if c_idx in range(5, 21) else '#,##0'
        c_gt.alignment = align_right

    for col_c in range(1, 22):
        ws.cell(row=cur_r, column=col_c).fill = fill_highlight
        ws.cell(row=cur_r, column=col_c).border = border_total

    # Render Part B (Amounts) and Part C (Entrepreneurs Count) - Strictly Dausa Only
    sections = [
        (40, "Distrbution of loan amount from different sources as per the usage", "Loan amount from different sources (Rs)", "amount"),
        (58, "Distrbution of entrepreneurs using loan from different sources", "Number of women entrepreneurs", "count")
    ]

    for start_r, banner_text, sub_text, mode in sections:
        ws.merge_cells(start_row=start_r, start_column=3, end_row=start_r, end_column=18)
        p_hdr = ws.cell(row=start_r, column=3, value=banner_text)
        p_hdr.font, p_hdr.fill, p_hdr.alignment = font_head, fill_header, align_center

        ws.cell(row=start_r+1, column=4, value=sub_text).font = font_subhead
        ws.cell(row=start_r+1, column=18, value="Total loan" if mode == "amount" else "Total WE").font = font_subhead
        ws.cell(row=start_r+1, column=18).alignment = align_right

        # Subheaders
        for c_idx, text in [(2, "#"), (3, "Loan Usage Purpose")] + [(i, name) for i, (name, _) in enumerate(capital_sources, start=4)]:
            c = ws.cell(row=start_r+2, column=c_idx, value=text)
            c.font, c.fill, c.alignment, c.border = font_subhead, fill_subhead, (align_left if c_idx == 3 else align_center), border_cell

        r_cursor = start_r + 3
        st_u = r_cursor
        for u_num, u_title, u_code in loan_usages:
            ws.cell(row=r_cursor, column=2, value=float(u_num)).font = font_regular
            ws.cell(row=r_cursor, column=2).alignment, ws.cell(row=r_cursor, column=2).border = align_center, border_cell

            ws.cell(row=r_cursor, column=3, value=u_title).font = font_regular
            ws.cell(row=r_cursor, column=3).alignment, ws.cell(row=r_cursor, column=3).border = align_left, border_cell

            for c_idx, (src_name, src_qg) in enumerate(capital_sources, start=4):
                matches = df_subsub_dausa[(df_subsub_dausa['Question_Group'] == src_qg) &
                                          (df_subsub_dausa['Question'] == 'SubTable_CapitalLoanUsage_LoanUsage') &
                                          (df_subsub_dausa['Answer_Enum'] == u_code)]
                if mode == "amount":
                    m_surveys = matches['Survey'].unique()
                    loan_recs = df_subsub_dausa[(df_subsub_dausa['Survey'].isin(m_surveys)) & (df_subsub_dausa['Question_Group'] == src_qg) &
                                                (df_subsub_dausa['Question'].isin([
                                                    'SubSubTable_CapitalArranged_FirstYear',
                                                    'SubSubTable_CapitalArranged_MidYear',
                                                    'SubSubTable_CapitalArranged_ThisYear'
                                                ]))]
                    val = float(loan_recs['Answer_Number'].dropna().sum())
                    fmt = FMT_CURRENCY
                else:
                    val = float(matches['Survey'].nunique())
                    fmt = FMT_INT

                c_val = ws.cell(row=r_cursor, column=c_idx, value=val)
                c_val.font = font_bold if val > 0 else font_regular
                c_val.number_format, c_val.alignment, c_val.border = fmt, align_right, border_cell

            tot_cell = ws.cell(row=r_cursor, column=18, value=f"=SUM(D{r_cursor}:Q{r_cursor})")
            tot_cell.font = font_bold
            tot_cell.number_format, tot_cell.alignment, tot_cell.border = (FMT_CURRENCY if mode == "amount" else FMT_INT), align_right, border_cell
            r_cursor += 1

        end_u = r_cursor - 1
        ws.cell(row=r_cursor, column=3, value="TOTAL ALL USAGES").font = font_bold
        ws.cell(row=r_cursor, column=3).alignment, ws.cell(row=r_cursor, column=3).fill, ws.cell(row=r_cursor, column=3).border = align_left, fill_highlight, border_total

        for c_idx in range(4, 19):
            cl = get_column_letter(c_idx)
            tot_col = ws.cell(row=r_cursor, column=c_idx, value=f"=SUM({cl}{st_u}:{cl}{end_u})")
            tot_col.font, tot_col.fill, tot_col.alignment, tot_col.border = font_bold, fill_highlight, align_right, border_total
            tot_col.number_format = FMT_CURRENCY if mode == "amount" else FMT_INT

    autofit_columns(ws, min_width=12, padding=3, custom_widths={'C': 38, 'U': 25})
