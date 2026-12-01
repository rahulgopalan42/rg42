Attribute VB_Name = "F1FollowUp"
Option Explicit

' F1 FOLLOW-UP IN THE SAME EMAIL THREAD (classic Outlook for Windows)
'
' How to use: open the batch's follow-up merge list(s) in Excel, then in Outlook press Alt+F8,
' choose F1_FollowUp_InThread and click Run.
' For every person in the list it finds the first email you sent them (subject below),
' REPLIES to that email (so it stays in the same thread), adds the follow-up text,
' then sends it or saves it in Drafts. It writes what it did into the Excel list.
' It skips people who replied, bounced, already got a follow-up, or were emailed too recently.

Private Const ORIGINAL_SUBJECT As String = "Exploring Formula 1 Team Partnership Opportunity"
Private Const MIN_WORKING_DAYS As Long = 4
Private Const PR_SMTP As String = "http://schemas.microsoft.com/mapi/proptag/0x39FE001E"

Public Sub F1_FollowUp_InThread()
    Dim xl As Object, wb As Object, lists As Collection, nContacts As Long, names As String
    Dim ans As VbMsgBoxResult, sendNow As Boolean

    On Error Resume Next
    Set xl = GetObject(, "Excel.Application")
    On Error GoTo 0
    If xl Is Nothing Then
        MsgBox "Please open the batch's follow-up merge list(s) in Excel first (for example 'Batch 01 - Follow-up 1 of 2 - B2B - Merge list (10 contacts).xlsx'), then run this again.", vbExclamation, "F1 follow-up"
        Exit Sub
    End If
    Set lists = New Collection
    For Each wb In xl.Workbooks
        If IsFollowUpList(wb.Worksheets(1)) Then
            lists.Add wb
            nContacts = nContacts + LastRowOf(wb.Worksheets(1)) - 1
            names = names & vbCrLf & "  " & wb.Name
        End If
    Next wb
    If lists.Count = 0 Then
        MsgBox "No follow-up merge list is open in Excel. Open the batch's 'Follow-up ... Merge list' file(s) from the zip and try again.", vbExclamation, "F1 follow-up"
        Exit Sub
    End If

    ans = MsgBox("Open follow-up lists:" & names & vbCrLf & nContacts & " contacts in total." & vbCrLf & vbCrLf & _
                 "YES = send the follow-ups now" & vbCrLf & _
                 "NO = save them in Drafts so you can check them first" & vbCrLf & _
                 "CANCEL = stop", vbYesNoCancel + vbQuestion, "F1 follow-up")
    If ans = vbCancel Then Exit Sub
    sendNow = (ans = vbYes)

    Dim ns As Object
    Set ns = Application.GetNamespace("MAPI")
    Dim firstMail As Object, followed As Object, drafts As Object, replied As Object, reports As Collection
    Set firstMail = CreateObject("Scripting.Dictionary"): firstMail.CompareMode = 1
    Set followed = CreateObject("Scripting.Dictionary"): followed.CompareMode = 1
    Set drafts = CreateObject("Scripting.Dictionary"): drafts.CompareMode = 1
    Set replied = CreateObject("Scripting.Dictionary"): replied.CompareMode = 1
    Set reports = New Collection
    IndexSent ns.GetDefaultFolder(5), firstMail, followed
    IndexDrafts ns.GetDefaultFolder(16), drafts
    IndexInbox ns.GetDefaultFolder(6), replied, reports

    Dim nDone As Long, nSkip As Long, nMissing As Long, k As Long
    For k = 1 To lists.Count
        ProcessList lists(k), sendNow, firstMail, followed, drafts, replied, reports, nDone, nSkip, nMissing
    Next k

    MsgBox IIf(sendNow, "Follow-ups sent: ", "Follow-ups saved in Drafts: ") & nDone & vbCrLf & _
           "Skipped (replied, bounced, already done or too early): " & nSkip & vbCrLf & _
           "First email not found: " & nMissing & vbCrLf & vbCrLf & _
           "The 'Follow-up status' column in each Excel list shows each person.", vbInformation, "F1 follow-up"
End Sub

Private Function IsFollowUpList(ByVal ws As Object) As Boolean
    IsFollowUpList = (FindCol(ws, "First_name") > 0 And FindCol(ws, "Email") > 0 And FindCol(ws, "Follow-up status") > 0 And FindCol(ws, "Date done") > 0)
End Function

Private Function LastRowOf(ByVal ws As Object) As Long
    LastRowOf = ws.Cells(ws.Rows.Count, FindCol(ws, "Email")).End(-4162).Row
End Function

Private Sub ProcessList(ByVal wb As Object, ByVal sendNow As Boolean, ByVal firstMail As Object, ByVal followed As Object, _
                        ByVal drafts As Object, ByVal replied As Object, ByVal reports As Collection, _
                        ByRef nDone As Long, ByRef nSkip As Long, ByRef nMissing As Long)
    Dim ws As Object, cFirst As Long, cEmail As Long, cStatus As Long, cDate As Long, lastRow As Long
    Dim i As Long, addr As String, fname As String, status As String
    Dim orig As Object, rep As Object
    Set ws = wb.Worksheets(1)
    cFirst = FindCol(ws, "First_name")
    cEmail = FindCol(ws, "Email")
    cStatus = FindCol(ws, "Follow-up status")
    cDate = FindCol(ws, "Date done")
    lastRow = LastRowOf(ws)

    For i = 2 To lastRow
        addr = LCase$(Trim$(CStr(ws.Cells(i, cEmail).Value)))
        fname = Trim$(CStr(ws.Cells(i, cFirst).Value))
        If fname = "" Then fname = "there"
        status = Trim$(CStr(ws.Cells(i, cStatus).Value))

        If addr = "" Or InStr(addr, "@") = 0 Then
            ' empty row
        ElseIf Left$(LCase$(status), 4) = "sent" Or Left$(LCase$(status), 5) = "draft" Then
            ' already handled on an earlier run
        ElseIf replied.Exists(addr) Then
            WriteStatus ws, i, cStatus, cDate, "Skipped: they replied to you"
            nSkip = nSkip + 1
        ElseIf Bounced(reports, addr) Then
            WriteStatus ws, i, cStatus, cDate, "Skipped: first email bounced (address not valid)"
            nSkip = nSkip + 1
        ElseIf followed.Exists(addr) Then
            WriteStatus ws, i, cStatus, cDate, "Skipped: a follow-up was already sent"
            nSkip = nSkip + 1
        ElseIf drafts.Exists(addr) Then
            WriteStatus ws, i, cStatus, cDate, "Skipped: a follow-up is already waiting in Drafts"
            nSkip = nSkip + 1
        ElseIf Not firstMail.Exists(addr) Then
            WriteStatus ws, i, cStatus, cDate, "Not found: no first email to this address in Sent Items"
            nMissing = nMissing + 1
        Else
            Set orig = firstMail(addr)
            If WorkingDaysSince(orig.SentOn) < MIN_WORKING_DAYS Then
                WriteStatus ws, i, cStatus, cDate, "Too early: first email sent " & Format$(orig.SentOn, "d mmm yyyy") & ". Run again later."
                nSkip = nSkip + 1
            Else
                Set rep = MakeFollowUp(orig, addr, fname)
                If sendNow Then
                    rep.Send
                    WriteStatus ws, i, cStatus, cDate, "Sent in the same thread"
                Else
                    rep.Save
                    WriteStatus ws, i, cStatus, cDate, "Draft saved in the same thread (check, then send)"
                End If
                nDone = nDone + 1
                followed(addr) = True
                DoEvents
            End If
        End If
    Next i
    wb.Save
End Sub

' Sends every follow-up draft (subject RE: Exploring Formula 1 Team Partnership Opportunity) waiting in Drafts.
Public Sub F1_SendFollowUpDrafts()
    Dim ns As Object, fld As Object, itm As Object, i As Long, n As Long, todo As Collection
    Set ns = Application.GetNamespace("MAPI")
    Set fld = ns.GetDefaultFolder(16)
    Set todo = New Collection
    For i = 1 To fld.Items.Count
        Set itm = fld.Items(i)
        If TypeName(itm) = "MailItem" Then
            If IsFollowUpSubject(itm.Subject) Then todo.Add itm
        End If
    Next i
    If todo.Count = 0 Then
        MsgBox "There are no follow-up drafts in Drafts.", vbInformation, "F1 follow-up"
        Exit Sub
    End If
    If MsgBox("Send " & todo.Count & " follow-up drafts now?", vbYesNo + vbQuestion, "F1 follow-up") <> vbYes Then Exit Sub
    For i = 1 To todo.Count
        todo(i).Send
        n = n + 1
        DoEvents
    Next i
    MsgBox n & " follow-ups sent.", vbInformation, "F1 follow-up"
End Sub

' ---------- helpers ----------

Private Function FindCol(ByVal ws As Object, ByVal header As String) As Long
    Dim c As Long
    For c = 1 To 30
        If LCase$(Trim$(CStr(ws.Cells(1, c).Value))) = LCase$(header) Then
            FindCol = c
            Exit Function
        End If
    Next c
    FindCol = 0
End Function

Private Sub WriteStatus(ByVal ws As Object, ByVal r As Long, ByVal cStatus As Long, ByVal cDate As Long, ByVal txt As String)
    ws.Cells(r, cStatus).Value = txt
    ws.Cells(r, cDate).Value = Format$(Now, "d mmm yyyy hh:nn")
End Sub

Private Function SubjectFilter() As String
    SubjectFilter = "@SQL=" & Chr(34) & "urn:schemas:httpmail:subject" & Chr(34) & " LIKE '%" & ORIGINAL_SUBJECT & "%'"
End Function

Private Function IsOriginalSubject(ByVal s As String) As Boolean
    IsOriginalSubject = (LCase$(Trim$(s)) = LCase$(ORIGINAL_SUBJECT))
End Function

Private Function IsFollowUpSubject(ByVal s As String) As Boolean
    Dim t As String
    t = LCase$(Trim$(s))
    IsFollowUpSubject = (InStr(t, LCase$(ORIGINAL_SUBJECT)) > 0) And (Left$(t, 3) = "re:")
End Function

Private Function SmtpOf(ByVal r As Object) As String
    Dim a As String
    On Error Resume Next
    a = r.Address
    If InStr(a, "@") = 0 Then a = r.PropertyAccessor.GetProperty(PR_SMTP)
    If InStr(a, "@") = 0 Then a = r.AddressEntry.GetExchangeUser.PrimarySmtpAddress
    On Error GoTo 0
    SmtpOf = LCase$(Trim$(a))
End Function

Private Function SenderSmtp(ByVal m As Object) As String
    Dim a As String
    On Error Resume Next
    a = m.SenderEmailAddress
    If InStr(a, "@") = 0 Then a = m.Sender.GetExchangeUser.PrimarySmtpAddress
    On Error GoTo 0
    SenderSmtp = LCase$(Trim$(a))
End Function

' Sent Items: first emails (exact subject) and follow-ups already sent (RE: subject), by recipient address.
Private Sub IndexSent(ByVal fld As Object, ByVal firstMail As Object, ByVal followed As Object)
    Dim items As Object, itm As Object, r As Object, addr As String
    Set items = fld.Items.Restrict(SubjectFilter())
    For Each itm In items
        If TypeName(itm) = "MailItem" Then
            For Each r In itm.Recipients
                addr = SmtpOf(r)
                If addr <> "" Then
                    If IsOriginalSubject(itm.Subject) Then
                        If firstMail.Exists(addr) Then
                            If itm.SentOn > firstMail(addr).SentOn Then Set firstMail(addr) = itm
                        Else
                            firstMail.Add addr, itm
                        End If
                    ElseIf IsFollowUpSubject(itm.Subject) Then
                        If Not followed.Exists(addr) Then followed.Add addr, True
                    End If
                End If
            Next r
        End If
    Next itm
End Sub

' Drafts: follow-ups already waiting, by recipient address.
Private Sub IndexDrafts(ByVal fld As Object, ByVal drafts As Object)
    Dim items As Object, itm As Object, r As Object, addr As String
    Set items = fld.Items.Restrict(SubjectFilter())
    For Each itm In items
        If TypeName(itm) = "MailItem" Then
            If IsFollowUpSubject(itm.Subject) Then
                For Each r In itm.Recipients
                    addr = SmtpOf(r)
                    If addr <> "" And Not drafts.Exists(addr) Then drafts.Add addr, True
                Next r
            End If
        End If
    Next itm
End Sub

' Inbox: real replies (not out-of-office) by sender address, and bounce reports.
Private Sub IndexInbox(ByVal fld As Object, ByVal replied As Object, ByVal reports As Collection)
    Dim items As Object, itm As Object, addr As String, s As String
    Set items = fld.Items.Restrict(SubjectFilter())
    For Each itm In items
        If TypeName(itm) = "ReportItem" Then
            reports.Add LCase$(itm.Body)
        ElseIf TypeName(itm) = "MailItem" Then
            s = LCase$(itm.Subject)
            If InStr(s, "automatic reply") = 0 And InStr(s, "out of office") = 0 And InStr(s, "autoreply") = 0 _
               And InStr(s, "auto:") = 0 And InStr(s, "undeliverable") = 0 And InStr(s, "delivery status") = 0 _
               And InStr(LCase$(itm.MessageClass), "ooftemplate") = 0 Then
                addr = SenderSmtp(itm)
                If addr <> "" And Not replied.Exists(addr) Then replied.Add addr, True
            ElseIf InStr(s, "undeliverable") > 0 Or InStr(s, "delivery status") > 0 Then
                reports.Add LCase$(itm.Body)
            End If
        End If
    Next itm
End Sub

Private Function Bounced(ByVal reports As Collection, ByVal addr As String) As Boolean
    Dim b As Variant
    For Each b In reports
        If InStr(CStr(b), addr) > 0 Then
            Bounced = True
            Exit Function
        End If
    Next b
    Bounced = False
End Function

Private Function WorkingDaysSince(ByVal d As Date) As Long
    Dim x As Date, n As Long
    x = DateValue(d)
    Do While x < Date
        x = x + 1
        If Weekday(x, vbMonday) <= 5 Then n = n + 1
    Loop
    WorkingDaysSince = n
End Function

Private Function Esc(ByVal s As String) As String
    s = Replace(s, "&", "&amp;")
    s = Replace(s, "<", "&lt;")
    s = Replace(s, ">", "&gt;")
    Esc = s
End Function

' The follow-up text, Arial 12, same spacing as the first email.
Private Function FollowUpHtml(ByVal firstName As String) As String
    Dim p As String, b As String
    p = "<p style=""margin:0;font-family:Arial,sans-serif;font-size:12pt;line-height:150%"">"
    b = p & "&nbsp;</p>"
    FollowUpHtml = "<div>" & _
        p & "Hi " & Esc(firstName) & ",</p>" & b & _
        p & "Just wanted to check in on my previous email. Keen to hear your thoughts and understand whether Formula 1 could be of interest as part of your wider marketing and commercial strategy.</p>" & b & _
        p & "Happy to arrange a quick call if it's something you'd be open to exploring.</p>" & b & _
        p & "Best,</p>" & _
        p & "Rahul</p>" & b & _
        "</div>"
End Function

Private Function InsertTop(ByVal html As String, ByVal add As String) As String
    Dim pos As Long, gt As Long
    pos = InStr(1, html, "<body", vbTextCompare)
    If pos = 0 Then
        InsertTop = add & html
        Exit Function
    End If
    gt = InStr(pos, html, ">")
    If gt = 0 Then
        InsertTop = add & html
        Exit Function
    End If
    InsertTop = Left$(html, gt) & add & Mid$(html, gt + 1)
End Function

' Reply to the first email (keeps the thread), addressed only to this person.
Private Function MakeFollowUp(ByVal orig As Object, ByVal addr As String, ByVal firstName As String) As Object
    Dim rep As Object, i As Long
    Set rep = orig.ReplyAll
    For i = rep.Recipients.Count To 1 Step -1
        If SmtpOf(rep.Recipients(i)) <> addr Then rep.Recipients.Remove i
    Next i
    If rep.Recipients.Count = 0 Then rep.Recipients.Add addr
    rep.Recipients(1).Type = 1
    rep.Recipients.ResolveAll
    rep.HTMLBody = InsertTop(rep.HTMLBody, FollowUpHtml(firstName))
    Set MakeFollowUp = rep
End Function
