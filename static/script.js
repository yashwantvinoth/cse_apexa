function getCurrentWeek() {
  var currentDate = moment();

  var weekStart = currentDate.clone().startOf('isoWeek');
  var weekEnd = currentDate.clone().endOf('isoWeek');

  var days = [];

  for (var i = 0; i <= 6; i++) {
    days.push(moment(weekStart).add(i, 'days').format("MMMM Do,dddd"));
  }
  console.log(days);
}


var courseArray = '';
const dateInputValues = [];

function myFunction() {
  document.getElementById("myDropdown").classList.toggle("show");
}

function filterFunction() {
  const input = document.getElementById("myInput");
  const filter = input.value.toUpperCase();
  const div = document.getElementById("myDropdown");
  const label = div.getElementsByTagName("label");
  const breakTag = div.getElementsByTagName("br");
  for (let i = 0; i < label.length; i++) {
    txtValue = label[i].textContent || label[i].innerText;
    const checkbox = document.getElementById(label[i].htmlFor);
    if (txtValue.toUpperCase().indexOf(filter) > -1) {
        label[i].style.display = "";
        breakTag[i].style.display = "";
      if (checkbox) {
        checkbox.style.display = "";
      }
    } else {
        label[i].style.display = "none";
        breakTag[i].style.display = "none";
      if (checkbox) {
        checkbox.style.display = "none";
      }
    }
  }
}


window.onclick = function(event) {
  if (!event.target.matches('.dropbtn') && !event.target.matches('.checkboxToggle') && !event.target.matches('.searchAP')) {
    var dropdowns = document.getElementsByClassName("dropdown-content");
    var i;
    for (i = 0; i < dropdowns.length; i++) {
      var openDropdown = dropdowns[i];
      if (openDropdown.classList.contains('show')) {
        openDropdown.classList.remove('show');
      }
    }
  }
}


  // List of AP courses
  
const apCourses = [
      "AP Calculus AB",
      "AP Calculus BC",
      "AP Statistics",
      "AP Biology",
      "AP Chemistry",
      "AP Physics 1: Algebra-Based",
      "AP Physics 2: Algebra-Based",
      "AP Physics C: Mechanics",
      "AP Physics C: Electricity and Magnetism",
      "AP Environmental Science",
      "AP Computer Science A",
      "AP Computer Science Principles",
      "AP Psychology",
      "AP World History: Modern",
      "AP European History",
      "AP United States History",
      "AP United States Government and Politics",
      "AP Comparative Government and Politics",
      "AP Macroeconomics",
      "AP Microeconomics",
      "AP English Language and Composition",
      "AP English Literature and Composition",
      "AP Spanish Language and Culture",
      "AP Spanish Literature and Culture",
      "AP French Language and Culture",
      "AP German Language and Culture",
      "AP Italian Language and Culture",
      "AP Latin",
      "AP Art History",
      "AP Music Theory",
      "AP 2-D Art and Design",
      "AP 3-D Art and Design",
      "AP Drawing",
      "AP Research",
      "AP Seminar",
      "AP Chinese Language and Culture",
      "AP Japanese Language and Culture",
      "AP Human Geography",
      "AP African American Studies"
];

const dropdown = document.getElementById("myDropdown");
const container = document.getElementById("testDatesContainer");

// Loop through each AP course and create a div for it
apCourses.forEach(course => {
  const checkbox = document.createElement("input");
  checkbox.type = "checkbox";
  checkbox.id = course.replace(/ /g, "_");
  checkbox.value = course;
  checkbox.className = "checkboxToggle";

  const label = document.createElement("label");
  label.htmlFor = checkbox.id;
  label.textContent = course;

  
  dropdown.appendChild(document.createElement("br"));
  dropdown.appendChild(checkbox);
  dropdown.appendChild(label);

// Above dynamically creates checkboxes and removes the problem we had that an extra checkbox would show up while filtering
  // Below dynamically creates inputs that ask the user the exam date for courses selected
  
  const dateID = `${course.replace(/ /g, "_")}_date`;
    const courseDiv = document.createElement("div");
    courseDiv.className = "toggleCourseQs";
    courseDiv.style.display = "none";
    const today = new Date(); // Get the current date
    const minDate = today.toISOString().split('T')[0]; // Minimum is today
  // Calculate the maximum date (52 days from today)
    const maxDate = new Date(today.getFullYear(), today.getMonth(), today.getDate() + 50).toISOString().split('T')[0];

    courseDiv.innerHTML = `
      <h2>When is your ${course} exam?</h2>
      <input type="date" id="${dateID}" style="margin-bottom: 10px;" min="${minDate}" max="${maxDate}">
    `;
    //courseDiv.input.min = minDate;
    //courseDiv.input.max = maxDate;
    document.getElementById("testDatesContainer").appendChild(courseDiv);
});


let courseButton = document.getElementById("selectAPCourses");
var checkboxes = document.querySelectorAll('.checkboxToggle');
var contentDivs = document.querySelectorAll('.toggleCourseQs');

var limit = 0;

document.getElementById('numberOfAP').addEventListener('input', function(event) {
  
  checkboxes.forEach((checkbox, index) => {
    contentDivs[index].style.display = 'none';
  })  

  checkboxes.forEach(checkbox => {
    checkbox.checked = false; // Corrected this line
  });
  
  if (this.value > 0 && this.value < 11 && this.value !== null && this.value !== "") {
    limit = parseInt(this.value);
    courseButton.disabled = false;
    document.getElementById('errorContainer').textContent = '';
  }
  else{
    courseButton.disabled = true;
    document.getElementById('errorContainer').textContent = `You need to input something in the box above between the range 1 - 10`;
  }
  event.preventDefault();
});




checkboxes.forEach((checkbox, index) => {
    checkbox.addEventListener('change', function(event) {
        const checkedCheckboxes = document.querySelectorAll('input[type="checkbox"]:checked');
        if (checkedCheckboxes.length > limit) {
            this.checked = false;
            document.getElementById('errorContainer').textContent = `You can only select ${limit} checkboxes.`;            
            return;
        }
        
        document.getElementById('errorContainer').textContent = '';

        if (this.checked){
          contentDivs[index].style.display = 'block';
          //courseArray += this.value;                  could use this but rather save values from the date function
        }
        else{
          contentDivs[index].style.display = 'none';
          // courseArray.replace(this.value, "");
        }
        //prevent page from reloading when clicking a form element
        event.preventDefault();
    });
});


var dateInputValuesDictionary = {};

//document.getElementById("submitPreferencesButton").addEventListener("click", submitPreferences);

function submitPreferences(){
 // event.preventDefault();

  var radios = document.getElementsByName("scheduleStrength");
  var chosenCalendarOrder;
  var errorMessage = document.getElementById("missingInfo");
  for (i=0; i< radios.length; i ++){
    if (radios[i].checked){ 
      chosenCalendarOrder = radios[i].value; 
      errorMessage.innerHTML = ""; 
      break; 
    }
  }
  
  var numberOfCourseSelectionDates = 0; 
  var numberOfCourseSelectionCheckbox = 0;
  courseArray = '';

  var atLeastOneCheckboxChecked = false; // Flag to track if at least one checkbox is checked

  checkboxes.forEach((checkbox, index) => {
    if (checkbox.checked) {
      atLeastOneCheckboxChecked = true;
      numberOfCourseSelectionCheckbox += 1; // Increment for each checked checkbox
    }
  });

  if (atLeastOneCheckboxChecked) {
    // Iterate through apCourses to check for filled date inputs
    apCourses.forEach(course => {
      const dateID = `${course.replace(/ /g, "_")}_date`;
      const dateInput = document.getElementById(dateID);
      
      // Add event listener to dynamically created date inputs
      dateInput.addEventListener('change', function() {
        const inputValue = this.value.trim(); // Get the value of the input field
        const dateIDFormatted = dateID.replace(/_date$/, '').replace(/_/g, ' ');
        const parts = inputValue.split("-");
        const year = parts[0];
        const month = convertMonthIntToWord(parts[1]);
        const day = parts[2];
        const inputValueFormatted = `${month}_${day}_${year}`;
        if (inputValue.length > 0) {
          dateInputValues[dateIDFormatted] = inputValueFormatted;
          Object.assign(dateInputValuesDictionary, dateInputValues);
          numberOfCourseSelectionDates += 1; // Increment only if date input is filled
        }
      });

      // Trigger the change event to check if the input is already filled
      dateInput.dispatchEvent(new Event('change'));
    });
  }


  if (numberOfCourseSelectionDates !== numberOfCourseSelectionCheckbox){
    errorMessage.innerHTML = "Make sure you have filled out all the boxes above";
    return;
  }
  if (numberOfCourseSelectionCheckbox == numberOfCourseSelectionDates){
    errorMessage.innerHTML = "";
  }


  if (chosenCalendarOrder === "yes" || chosenCalendarOrder === "no"){
      courseArray = chosenCalendarOrder;  
  }

  else{
    errorMessage.innerHTML = "Make sure you have filled out all the boxes above";
    return;
  }
  
  dateInputValuesDictionary = JSON.stringify(dateInputValuesDictionary);
  //alert(dateInputValuesDictionary + courseArray);
  //dateInputValuesDictionary = JSON.parse(dateInputValuesDictionary);
  //errorMessage.innerHTML = dateInputValuesDictionary;
  //return courseArray;

  document.getElementById("coursesAndDates").value = dateInputValuesDictionary;
  document.getElementById("preferences").value = courseArray;
  alert(dateInputValuesDictionary);
  document.getElementById("preferencesForm").submit();
}

function convertMonthIntToWord(numberOfMonth){
  if (numberOfMonth === '01') {
    return 'January';
  } else if (numberOfMonth === '02') {
    return 'February';
  } else if (numberOfMonth === '03') {
    return 'March';
  } else if (numberOfMonth === '04') {
    return 'April';
  } else if (numberOfMonth === '05') {
    return 'May';
  } else if (numberOfMonth === '06') {
    return 'June';
  } else if (numberOfMonth === '07') {
    return 'July';
  } else if (numberOfMonth === '08') {
    return 'August';
  } else if (numberOfMonth === '09') {
    return 'September';
  } else if (numberOfMonth === '10') {
    return 'October';
  } else if (numberOfMonth === '11') {
    return 'November';
  } else if (numberOfMonth === '12') {
    return 'December';
  }  
}
