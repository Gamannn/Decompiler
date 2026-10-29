pragma solidity ^0.4.24;

library SafeMath {

  function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {

    if (a == 0) {
      return 0;
    }

    c = a * b;
    assert(c / a == b);
    return c;
  }

  function div(uint256 a, uint256 b) internal pure returns (uint256) {

    return a / b;
  }

  function sub(uint256 a, uint256 b) internal pure returns (uint256) {
    assert(b <= a);
    return a - b;
  }

  function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
    c = a + b;
    assert(c >= a);
    return c;
  }
}

contract Colorful {
    address public owner;
    address private newOwner;
    mapping(uint => address) players;
    mapping(address => string) playerColors;
    mapping(address => uint) playerScores;
    uint totalPlayers;
    uint topScore;
    uint secondScore;
    uint thirdScore;
    uint fourthScore;
    uint fifthScore;
    uint sixthScore;
    uint seventhScore;
    uint eighthScore;
    uint ninthScore;
    uint tenthScore;
    string colorBlack = "black";
    string colorBlue = "blue";
    string colorGreen = "green";
    string colorOrange = "orange";
    string colorPink = "pink";
    string colorPurple = "purple";
    string colorRed = "red";
    string colorTeal = "teal";
    string colorWhite = "white";
    string colorYellow = "yellow";
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed nextOwner
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function view28() external view returns(address, string memory, uint, uint, uint, uint, uint, uint, uint, uint, uint) {
        return (players[28], playerColors[players[28]], playerScores[players[28]], playerScores[players[29]], playerScores[players[30]], playerScores[players[31]], playerScores[players[32]], playerScores[players[33]], playerScores[players[34]], playerScores[players[35]], playerScores[players[36]]);
    }
    function changeColorGreen() external payable {
        require(playerScores[msg.sender] > 0);
        require(msg.value == 0.000000000000000001 ether);

        playerScores[msg.sender]++;
        playerColors[msg.sender] = colorGreen;
    }
    function setColorYellow() external payable {
        require(playerScores[msg.sender] == 0);
        require(msg.value == 0.000000000000000001 ether);

        playerScores[msg.sender]++;
        playerColors[msg.sender] = colorYellow;
    }
    function view36() external view returns(address, string, uint, uint, uint, uint, uint, uint, uint, uint, uint){
        return (players[36], playerColors[players[36]], playerScores[players[36]], playerScores[players[37]], playerScores[players[38]], playerScores[players[39]], playerScores[players[40]], playerScores[players[41]], playerScores[players[42]], playerScores[players[43]], playerScores[players[44]]);
    }
    function changeColorBlack() external payable {
        require(playerScores[msg.sender] > 0);
        require(msg.value == 0.000000000000000001 ether);

        totalPlayers += 1;
        playerScores[msg.sender] += 1;
        playerColors[msg.sender] = colorBlack;
    }
    function setColorGreen() external payable {
        require(playerScores[msg.sender] == 0);
        require(msg.value == 0.000000000000000001 ether);

        playerScores[msg.sender]++;
        playerColors[msg.sender] = colorGreen;
    }
    function setColorTeal() external payable {
      require(playerScores[msg.sender] == 0);
      require(msg.value == 0.000000000000000001 ether);

      totalPlayers += 1;
      playerScores[msg.sender] += 1;
      playerColors[msg.sender] = colorTeal;
    }
    function view50() external view returns(address, string, uint, uint, uint, uint, uint, uint, uint, uint, uint){
        return (players[50], playerColors[players[50]], playerScores[players[50]], playerScores[players[49]], playerScores[players[48]], playerScores[players[47]], playerScores[players[46]], playerScores[players[45]], playerScores[players[44]], playerScores[players[43]], playerScores[players[42]]);
    }
    function setColorBlue() external payable {
      require(playerScores[msg.sender] == 0);
      require(msg.value == 0.000000000000000001 ether);

      secondScore += 1;
      playerScores[msg.sender] += 1;
      playerColors[msg.sender] = colorBlue;
    }
    function withdraw() external onlyOwner {
      address payable __self = address(this);
      owner.transfer(__self.balance);
    }
    function view34() external view returns (string, string, uint, uint, uint, uint, uint, uint, uint, uint, uint) {
        return (
            playerColors[players[2]],
            playerColors[players[3]],
            playerScores[players[2]],
            playerScores[players[3]],
            playerScores[players[4]],
            playerScores[players[5]],
            playerScores[players[6]],
            playerScores[players[7]],
            playerScores[players[8]],
            playerScores[players[9]],
            playerScores[players[10]]
        );
    }
    function changeColorYellow() external payable {
        require(playerScores[msg.sender] > 0);
        require(msg.value == 0.000000000000000001 ether);

        playerScores[msg.sender]++;
        playerColors[msg.sender] = colorYellow;
    }
    function view44() external view returns(address, string memory, uint){
        return (players[44], playerColors[players[44]], playerScores[players[44]]);
    }
    function changeColorWhite() external payable {
      require(playerScores[msg.sender] > 0);
      require(msg.value == 0.000000000000000001 ether);

      totalPlayers += 1;
      playerScores[msg.sender] += 1;
      playerColors[msg.sender] = colorWhite;
    }
    function setColorOrange() external payable {
      require(playerScores[msg.sender] == 0);
      require(msg.value == 0.000000000000000001 ether);

      secondScore += 1;
      playerScores[msg.sender] += 1;
      playerColors[msg.sender] = colorOrange;
    }
    function sendMessage(string message) external payable {
        require(playerScores[msg.sender] > 0);

        if(totalPlayers == 22){
            totalPlayers = 22;
        } else {
            totalPlayers += 1;
        }

        players[totalPlayers] = msg.sender;
        playerColors[msg.sender] = playerColors[players[playerScores[msg.sender]]];

        playerColors[players[playerScores[msg.sender]]] = message;
    }
    function changeColorTeal() external payable {
      require(playerScores[msg.sender] > 0);
      require(msg.value == 0.000000000000000001 ether);

      totalPlayers += 1;
      playerScores[msg.sender] += 1;
      playerColors[msg.sender] = colorTeal;
    }
    function changeColorPurple() external payable {
        require(playerScores[msg.sender] > 0);
        require(msg.value == 0.000000000000000001 ether);

        playerScores[msg.sender]++;
        playerColors[msg.sender] = colorPurple;
    }
    function changeColorBlue() external payable {
        require(playerScores[msg.sender] > 0);
        require(msg.value == 0.000000000000000001 ether);

        secondScore += 1;
        playerScores[msg.sender] += 1;
        playerColors[msg.sender] = colorBlue;
    }
    function view60() external view returns(address, address, string memory, uint, uint, uint, uint, uint, uint, uint, uint){
        return (players[59], players[60], playerColors[players[60]], playerScores[players[59]], playerScores[players[60]], playerScores[players[61]], playerScores[players[62]], playerScores[players[63]], playerScores[players[64]], playerScores[players[65]], playerScores[players[66]], playerScores[players[67]]);
    }
    function setColorWhite() external payable {
      require(playerScores[msg.sender] == 0);
      require(msg.value == 0.000000000000000001 ether);

      totalPlayers += 1;
      playerScores[msg.sender] += 1;
      playerColors[msg.sender] = colorWhite;
    }
    function changeColorRed() external payable {
        require(playerScores[msg.sender] > 0);
        require(msg.value == 0.000000000000000001 ether);

        secondScore += 1;
        playerScores[msg.sender] += 1;
        playerColors[msg.sender] = colorRed;
        setPlayerColor(msg.sender, playerColors[msg.sender]);
    }
    function setPlayerColor(address _playerAddress, string _color) private {
        playerColors[_playerAddress] = _color;
    }
    function setColorRed() external payable {
      require(playerScores[msg.sender] == 0);
      require(msg.value == 0.000000000000000001 ether);

      secondScore += 1;
      playerScores[msg.sender] += 1;
      playerColors[msg.sender] = colorRed;
    }
    function view30() external view returns(address, address, string memory, string memory, string memory) {
        return (players[30], players[29], playerColors[players[30]], playerColors[players[29]], playerColors[players[28]]);
    }
    function colorLeaderboard() public view returns(uint, uint, uint, uint, uint, uint, uint, uint, uint, uint, uint){
      return(playerScores[msg.sender], topScore, secondScore, thirdScore, fourthScore, fifthScore, sixthScore, seventhScore, eighthScore, ninthScore, tenthScore, totalPlayers);
    }
    function setColorBlack() external payable {
      require(playerScores[msg.sender] == 0);
      require(msg.value == 0.000000000000000001 ether);

      totalPlayers += 1;
      playerScores[msg.sender] += 1;
      playerColors[msg.sender] = colorBlack;
    }
    function setColorPurple() external payable {
      require(playerScores[msg.sender] == 0);
      require(msg.value == 0.000000000000000001 ether);

      totalPlayers += 1;
      playerScores[msg.sender] += 1;
      playerColors[msg.sender] = colorPurple;
    }
    function setColorPink() external payable {
      require(playerScores[msg.sender] == 0);
      require(msg.value == 0.000000000000000001 ether);

      totalPlayers += 1;
      playerScores[msg.sender] += 1;
      playerColors[msg.sender] = colorPink;
    }
    function changeColorPink() external payable {
      require(playerScores[msg.sender] > 0);
      require(msg.value == 0.000000000000000001 ether);

      playerScores[msg.sender]++;
      playerColors[msg.sender] = colorPink;
    }
    function changeColorOrange() external payable {
      require(playerScores[msg.sender] > 0);
      require(msg.value == 0.000000000000000001 ether);

      secondScore += 1;
      playerScores[msg.sender] += 1;
      playerColors[msg.sender] = colorOrange;
    }
    function view68() external view returns(address, string memory, uint){
        return (players[8], playerColors[players[8]], playerScores[players[8]]);
    }
    function view62() external view returns (string, string, uint, uint, uint, uint, uint, uint, uint, uint, uint) {
        return (
            playerColors[players[1]],
            playerColors[players[2]],
            playerScores[players[1]],
            playerScores[players[2]],
            playerScores[players[3]],
            playerScores[players[4]],
            playerScores[players[5]],
            playerScores[players[6]],
            playerScores[players[7]],
            playerScores[players[8]],
            playerScores[players[9]]
        );
    }
    function view32() external view returns(address, string memory, uint){
        return (players[32], playerColors[players[32]], playerScores[players[32]]);
    }
    function view48() external view returns(address, string, uint){
        return (players[47], playerColors[players[47]], playerScores[players[47]]);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
      require(_newOwner != address(0));
      emit OwnershipTransferred(owner, _newOwner);
      owner = _newOwner;
    }
    function view46() external view returns (string, string, uint){
        return (playerColors[players[45]], playerColors[players[46]], playerScores[players[46]]);
    }
    function myColorIs() public view returns(string){
      return playerColors[msg.sender];
    }
}


// dropped 13 malformed fragment(s) from the model output
