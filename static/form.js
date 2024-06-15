// Adding dynamic fields to form1

function firstyearcheck(){
    var firstcheck = document.getElementById("firstyearbox")
    if(firstcheck.checked == true){
      var semradio = document.getElementById("sem-radio")
      semradio.innerHTML = ""
      $("#sem-radio").css("display", "none");
      var dynamicfield = document.getElementById("dynamic");
      dynamicfield.innerHTML = "";
  
    }
    else{
      var firstcheck = document.getElementById("firstyearbox");
      firstcheck.checked = false;
      var semradio = document.getElementById("sem-radio")
      var sem1 = document.getElementById("sem1")
      // console.log(sem1)
      if (sem1 == null){
  
        semradio.innerHTML = "<p class=staticp >What semester are you currently in</p> <label><input type=radio name=sem  id=sem1 value=2  onchange=getCurrentYear() />First Semester</label> <label><input required type=radio name=sem id=sem2 value=3 onchange=getCurrentYear() />Second Semester</label>"
      }
      $("#sem-radio").css("display", "");
  
    }
  }
  function selectSem(event){
    var ele = document.getElementsByName("sem")
    for(var i=0;i<ele.length;i++){
      if (ele[i].checked == true) {
        getCurrentYear();
        break;
      }
    }
  
    var value1 = event.value;
    if (value1 == "1"){
      var sem1 = document.getElementById("sem1")
      // console.log(sem1)
      var firstcheck = document.getElementById("firstyearbox");
      firstcheck.checked = false;
      if (sem1 == null){
        var semradio = document.getElementById("sem-radio")
        semradio.innerHTML = "<p class=staticp >What semester are you currently in</p> <label><input type=radio name=sem  id=sem1 value=2  onchange=getCurrentYear() />First Semester</label> <label><input required type=radio name=sem id=sem2 value=3 onchange=getCurrentYear() />Second Semester</label>"
      }
      
  
      $("#firstyear").css("display", "");
      $("#sem-radio").css("display", "");
    }
    else if (value1 != ""){
      var semradio = document.getElementById("sem-radio")
      var sem1 = document.getElementById("sem1")
      // console.log(sem1)
      if (sem1 == null){
        semradio.innerHTML = "<p class=staticp >What semester are you currently in</p> <label><input type=radio name=sem  id=sem1 value=2  onchange=getCurrentYear() />First Semester</label> <label><input required type=radio name=sem id=sem2 value=3 onchange=getCurrentYear() />Second Semester</label>"
      }
      $("#firstyear").css("display", "none");
      $("#sem-radio").css("display", "");
    }
    else{
      var firstcheck = document.getElementById("firstyearbox");
      firstcheck.checked = false;
      $("#sem-radio").css("display", "none");
  
   } 
  }
  
  function now(event){
    var sel = $("#" + event);
    sel.data("prev",sel.val());
    // console.log("old =" + sel.data("prev"))
  }
  
  function resitCheck(event){
    var x = event.id;
    var cnum = x.substring(6)
    var mnau = cnum.toString()
    mnau = mnau.substring(mnau.length-3)
    // console.log("mnau= " + mnau + " cnum =" + cnum )
    var credit = "chcourse" + mnau
    // console.log(credit)
    var chx = document.getElementById(credit).value;
    var grade = document.getElementById(x).value;
    if (grade == "E" || grade == "F"){
      newDiv = document.createElement("div")
      
    //   console.log("first = resitradio" + x)
      selectHTML = "";
      selectHTML += "<p> Please have you written resit for course" + x.substring(x.length-1) + "</p>";
      selectHTML += "<input type=radio name=resit" + x + " id=resit" + x + " value=yes" + " onchange=getResitGrade(event," + mnau +")" + " />" + "Yes"
      selectHTML += "<input type=radio name=resit" + x + " id=resit" + x + " value=no" + " onchange=getResitGrade(event," + mnau +")" + " />" + "No"
      newDiv.innerHTML = selectHTML;
      var jkl = document.getElementById("resitradio" + mnau)
      if (jkl == null){
  
        newDiv.setAttribute("id", "resitradio" + mnau)
        newDiv.setAttribute("class", "resitradio")
        document.getElementById("individualGrade" + mnau).appendChild(newDiv);
      }
      else{
        newDiv.setAttribute("id", "maindivresit" + x);
        // console.log(newDiv)
       // if(newDiv.id ==  "maindivresitcourseresitresitcourse" + mnau){
          
        //  document.getElementById("resitradio"+ mnau).appendChild(newDiv);
        // }
        // else{
        var fatherdiv = "divresit" + x.substring(0, x.length-19) + mnau
        // console.log("fatherdiv = " + fatherdiv)
        var check1 = document.getElementById(fatherdiv);
        if (check1 == null){
          document.getElementById("resitradio"+ mnau).appendChild(newDiv);
        }
        else{
  
          document.getElementById(fatherdiv).appendChild(newDiv);
        }
        // }
      }
    }
    else{
      if (event.id == "course" + mnau){
  
        try{
          document.getElementById("resitradio" + mnau).innerHTML = ""
        }
        catch(error){
          ;
        }
      }
      else{
        try{
          childdiv = "maindivresit" + event.id.substring(0, event.id.length-3) + mnau;
        //    console.log(childdiv)
          document.getElementById(childdiv).remove()
        }
        catch(error){
          ;
        }
      }
    }
  }
  function getResitGrade(event, cnum){
    // console.log(event.target.id)
    //var cnum = event.target.id
    var rname = event.target.value
    // console.log("cnum=" + cnum)
    // console.log("rname=" + rname)
    // console.log("second = resitradio" + cnum.substring(5))
  
    // var man = $("input[name=rname]:checked").val()
    // console.log(man)
    if (rname == "yes"){
      // var x = x;
      // var cnum = cnum
      // var x = cnum
      // console.log(x)
      var mnau = cnum.toString()
      var credit = "chcourse" + mnau.substring(mnau.length-3)
    //   console.log(credit)
      var chx = document.getElementById(credit).value;
      
      newDiv = document.createElement("div")
      selectHTML = "";
      selectHTML += "<div id=resitgrade" + cnum + ">"
        
        selectHTML += "<h6> Please select your resit grade and credit hours for Course1</h6>"
        selectHTML += "<p id=gradecreditp> Grade &emsp; &emsp; &emsp; &nbsp; &nbsp; Credit Hour </p>"
        selectHTML += "<select required" + " onchange=resitCheck(this)" + " id=courseresit" + event.target.id + " name=resitcourse" + cnum + ">";
          selectHTML += "<option selected disabled hidden value=" + " "  + ">" + "Please select" + "</option>";
          selectHTML += "<option value=N/A>" + "N/A" + "</option>"
          selectHTML += "<option value=A>" + "A" + "</option>"
          selectHTML += "<option value=B+>" + "B+" + "</option>"
          selectHTML += "<option value=B>" + "B" + "</option>"
          selectHTML += "<option value=C+>" + "C+" + "</option>"
          selectHTML += "<option value=C>" + "C" + "</option>"
          selectHTML += "<option value=D+>" + "D+" + "</option>"
          selectHTML += "<option value=D>" + "D" + "</option>"
          selectHTML += "<option value=E>" + "E" + "</option>"
          selectHTML += "<option value=F>" + "F" + "</option>"
          selectHTML +=  "</select>"
          // selectHTML += "<p>" + "What is the Credit Hours for Course" + i + "</p>";
          // selectHTML += "<div style=text-align:" + "center;" +  " class=chcenter" + ">"
            selectHTML += "<select required id=chcourseresit" + cnum + " name=chcourseresit" + cnum + ">";
              // selectHTML += "<option disabled hidden value= " + " "  + ">" + "Please select" + "</option>";
              selectHTML += "<option selected value=" + chx + ">" + chx + "</option>"
              selectHTML += "</select>"
              selectHTML += "</div>"
              newDiv.innerHTML = selectHTML;
              var mns = event.target.id.substring(5)
          
              newDiv.setAttribute("id", "div" + event.target.id)
              try{
                document.getElementById("maindiv" + event.target.id).appendChild(newDiv);
              }
              catch(error){
          
                document.getElementById("resitradio" + cnum).appendChild(newDiv);
              }
              
              
              // newDiv.setAttribute("id", "div" + event.target.id)
  
              
      
    }
    else{
      // console.log(event)
      document.getElementById('div' + event.target.id).remove();
      // console.log('#maindiv' + event.target.id)
      // console.log(document.getElementById('maindiv' + event.target.id).innerHTML);
  
    }
  }
  
  function getGrades(event){
   now(event.id)
   var x = event.value;
   x++;
   var year = event.id[10]
   var sem = event.id[11]
   var count = 0;
  //    console.log("year " + year)
  //    console.log(sem + "sem")
   try{
     document.getElementById("getGradesDiv" + year + sem).remove();
     // count = parseInt()
   }
   catch (error) {
     ;
   }
  
   var newDiv = document.createElement('fieldset');
   
   newDiv.setAttribute("id", "getGradesDiv" + year + sem);
   selectHTML = "";
   selectHTML = "<p>Please enter grades for Courses offered " + "in Level" + year + "00 Semester" + sem + "</p>";
   selectHTML += "<br>"
  
   for(i = 1; i < x; i++) {
    selectHTML += "<div id=individualGrade" + year + sem + i + " class=individualGrade" + ">"
    selectHTML += "<br>"
    selectHTML += "<h6>" + "Please select your grade and credit hours for Course" + i + "</h6>"
    selectHTML += "<p id=gradecreditp> Grade &emsp; &emsp; &emsp; &nbsp; &nbsp; Credit Hour </p>"
    selectHTML += "<select required" + " onchange=resitCheck(this)" + " id=course" + year + sem + i + " name=course" + year + sem + i + ">";
    selectHTML += "<option selected disabled hidden value=" + " "  + ">" + "Please select" + "</option>";
    selectHTML += "<option value=N/A>" + "N/A" + "</option>"
    selectHTML += "<option value=A>" + "A" + "</option>"
    selectHTML += "<option value=B+>" + "B+" + "</option>"
    selectHTML += "<option value=B>" + "B" + "</option>"
    selectHTML += "<option value=C+>" + "C+" + "</option>"
    selectHTML += "<option value=C>" + "C" + "</option>"
    selectHTML += "<option value=D+>" + "D+" + "</option>"
    selectHTML += "<option value=D>" + "D" + "</option>"
    selectHTML += "<option value=E>" + "E" + "</option>"
    selectHTML += "<option value=F>" + "F" + "</option>"
    selectHTML +=  "</select>"
    // selectHTML += "<p>" + "What is the Credit Hours for Course" + i + "</p>";
   // selectHTML += "<div style=text-align:" + "center;" +  " class=chcenter" + ">"
    selectHTML += "<select required id=chcourse" + year + sem + i + " name=chcourse" + year + sem + i + ">";
    selectHTML += "<option disabled hidden value= " + " "  + ">" + "Please select" + "</option>";
    selectHTML += "<option selected value=3>" + "3" + "</option>"
    selectHTML += "<option value=2>" + "2" + "</option>"
    selectHTML += "<option value=1>" + "1" + "</option>"
    selectHTML +=  "</select>"
    selectHTML += "</div>"
   }
  //    console.log(selectHTML);
   newDiv.innerHTML = selectHTML;
   document.getElementById("numCoursesDiv" + year + sem).appendChild(newDiv);
  //    console.log(x);
  }
  
  function getCurrentYear() { 
   document.getElementById("dynamic").innerHTML = "";
   document.getElementById("dynamic").innerHTML += "<h4 id=big-text>Please input your grades in their respective semesters column</h4>";
   var cyear = parseInt($("#level").val());
   cyear++; 
   var csem = parseInt($("input[name='sem']:checked").val());
   csem++; 
  //    console.log(cyear)
  //    console.log(csem)
   var sem = 1;
   var year = 1; 
   for(let i = 1; i < cyear; i++){ 
    for(let j=1; j < 3; j++){ 
     if (i == cyear - 1 && j == csem - 1){ 
      break; 
     } 
     var a = document.createElement("h3");
     var newptext = "<h4>" + "Level " + i + "00" + " Semester " + j + "</h4>";
     // newptext += "<br>"
     // document.getElementById("dynamic").appendChild(a);
     var newp = document.createElement("h4"); 
     newptext += "<h6> How many courses did you offer in this semester: </h6>" ;
     a.innerHTML += newptext; 
     a.setAttribute("id", "Div" + i + j);
     // document.getElementById("dynamic").appendChild(newp); 
     
     
     var newDiv = document.createElement('fieldset');
     newDiv.setAttribute("class", "numCoursesDiv");
     newDiv.setAttribute("id", "numCoursesDiv" + i + j);
     var selectHTML = "";
     selectHTML += newptext;
     if (i==cyear -1 && j == csem -2){
       selectHTML += "<p>Click on 'Remove Sem' If you don't have any grades for this sem</p>"
       
      }
      selectHTML += "<select " + " id=" + "numCourses" + i + j + " name =" + "numCourses" + i + j + " onchange =" +"getGrades(this)" + " onmouseover=now(this.id)" + " required=true" + " >" ;
        selectHTML += "<option selected disabled hidden value= " + " " + ">" + "Please select" + "</option>"
        for(k = 1; k < 11; k++){
          selectHTML += "<option value=" + k + ">" + k + "</option>"
        }
        selectHTML += "</select>"
        if (i==cyear -1 && j == csem -2){
          selectHTML += "<button id=s" + i + j + " onclick=removeSem(this.id)" +">" + "Remove Sem" + "</button>";
          
        }
     newDiv.innerHTML = selectHTML
     document.getElementById("dynamic").appendChild(newDiv)
     
    } 
   }
  }
  function removeSem(eventid) {
    var x = eventid.substring(1);
    var y = "numCoursesDiv" + x
    document.getElementById(y).innerHTML = "";
    var cyear = parseInt($("#level").val());
    var newyear = cyear - 1
    
    var csem = parseInt($("input[name='sem']:checked").val());
    if (csem == 2){
      document.getElementById("sem2").checked = true;
      document.getElementById("level").value = newyear;
    //  console.log("oldyear= " + cyear)
    //  console.log("newyear= " + document.getElementById("level").value)
    //  console.log("oldsem= " + csem)
    //  console.log("newsem= " + ($("input[name='sem']:checked").val()))
    }
    else{
      document.getElementById("sem1").checked = true;
    //   console.log("oldsem= " + csem)
    //   console.log("newsem= " + ($("input[name='sem']:checked").val()))
      // console.log("oldsem= " + csem)
      // console.log("newsem= " + document.getElementByName("sem").value)
   }
  }