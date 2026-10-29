pragma solidity ^0.4.24;

contract ColorGame {
    address public owner;
    mapping(uint256 => address) players;
    mapping(uint256 => string) playerColors;
    mapping(uint256 => uint256) playerScores;
    uint256 totalPlayers;
    uint256 totalScore;
    uint256 red;
    uint256 blue;
    uint256 green;
    uint256 orange;
    uint256 pink;
    uint256 purple;
    uint256 teal;
    uint256 white;
    uint256 yellow;
    event PlayerJoined(
        uint256 indexed id,
        address indexed addr,
        string color
    );
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function changeColorGreen() public payable {
        require(playerScores[msg.sender] > 0);
        require(msg.value == 0.000000000000000001 ether);

        green += 1;
        playerScores[msg.sender] += 1;
        playerColors[msg.sender] = "#67d75c";
    }
    function setColorYellow() public payable {
        require(players[msg.sender] == address(0));
        require(msg.value == 0.000000000000000001 ether);
        yellow += 1;
        playerScores[msg.sender] += 1;
        playerColors[msg.sender] = "#eade35";
    }
    function view36()
    public
    view
    returns (
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256
    )
    {
        return (
            red,
            blue,
            green,
            orange,
            pink,
            purple,
            teal,
            white,
            yellow,
            totalPlayers
        );
    }
    function changeColorBlack() external payable {
        require(players[msg.sender] > 0);
        require(msg.value == 0.000000000000000001 ether);

        white++;
        playerScores[players[msg.sender]] += 1;
        playerColors[players[msg.sender]] = "#212121";
    }
    function setColorGreen() external payable {
        require(players[msg.sender] == address(0));
        require(msg.value == 0.000000000000000001 ether);

        green += 1;
        playerScores[green] += 1;
        playerColors[green] = "#67d75c";
    }
    function view64()
    public
    view
    returns (
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256
    )
    {
        return (
            red,
            blue,
            green,
            orange,
            pink,
            purple,
            teal,
            white,
            yellow,
            totalPlayers
        );
    }
    function setColorTeal() external payable {
        require(players[msg.sender] == address(0));
        require(msg.value == 0.000000000000000001 ether);

        teal += 1;
        players[msg.sender] = msg.sender;
        playerColors[msg.sender] = "#86e3db";
        playerScores[msg.sender] = add(playerScores[msg.sender], 1);
    }
    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a && c >= b);
        return c;
    }
    function view50()
    public
    view
    returns (
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256
    )
    {
        return (
            red,
            blue,
            green,
            orange,
            pink,
            purple
        );
    }
    function setColorBlue() external payable {
        require(players[msg.sender] == address(0));
        require(msg.value == 0.000000000000000001 ether);

        blue += 1;
        playerScores[blue] += 1;
        playerColors[msg.sender] = "#4765ef";
    }
    function withdraw() external onlyOwner {
        owner.transfer(address(this).balance);
    }
    function changeColorYellow() public payable {
        require(playerColors[msg.sender] > 0);
        require(msg.value == 0.000000000000000001 ether);

        yellow += 1;
        playerScores[msg.sender] += 1;
        playerColors[msg.sender] = "#eade35";
    }
    function view44()
    public
    view
    returns (
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256
    )
    {
        return (
            red,
            blue,
            green,
            orange,
            pink,
            purple,
            teal,
            white,
            yellow,
            totalScore
        );
    }
    function changeColorWhite() public payable {
        require(players[msg.sender] > 0);
        require(msg.value == 0.000000000000000001 ether);

        white += 1;
        playerScores[players[msg.sender]] += 1;
        myColorIs("#cccc", "white");
    }
    function setColorOrange() external payable {
        require(players[msg.sender] == address(0));
        require(msg.value == 0.000000000000000001 ether);

        orange += 1;
        playerScores[orange] += 1;
        playerColors[orange] = "#f8ac28";
    }
    function sendMessage( string message ) public {

        require(players[msg.sender] > 0);

        if(red == 1){
            red = 21;
        }

        red++;
        players[red] = msg.sender;
        playerColors[players[red]] = playerColors[msg.sender];
        playerScores[players[red]] = add(playerScores[players[red]], 1);
        emit PlayerJoined(red, msg.sender, playerColors[msg.sender]);
    }
    function changeColorTeal() external payable {
        require(players[msg.sender] > 0);
        require(msg.value == 0.000000000000000001 ether);

        teal += 1;
        playerColors[players[msg.sender]] = "#86e3db";
        playerScores[players[msg.sender]] = add(playerScores[players[msg.sender]], 1);
    }
    function changeColorPurple() public payable {
        require(players[msg.sender] > 0);
        require(msg.value == 0.000000000000000001 ether);

        purple += 1;
        playerColors[players[msg.sender]] = "#9B5Aea";
        playerScores[players[msg.sender]] = add(playerScores[players[msg.sender]], 1);
    }
    function view42()
    public
    view
    returns (
        uint256,
        string memory,
        uint256,
        uint256,
        uint256
    )
    {
        return (
            playerScores[42],
            playerColors[42],
            playerScores[43],
            playerScores[44],
            playerScores[45]
        );
    }
    function view24()
    public
    view
    returns (
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256
    )
    {
        return (
            playerScores[1],
            playerScores[2],
            playerScores[3],
            playerScores[4],
            playerScores[5],
            playerScores[6]
        );
    }
    function changeColorBlue() external payable {
        require(players[msg.sender] > 0);
        require(msg.value == 0.000000000000000001 ether);

        blue += 1;
        playerScores[players[msg.sender]] += 1;
        playerColors[players[msg.sender]] = "#4765ef";
    }
    function setColorWhite() external payable {
        require(players[msg.sender] == address(0));
        require(msg.value == 0.000000000000000001 ether);

        totalPlayers += 1;
        playerScores[totalPlayers] += 1;
        playerColors[players[totalPlayers]] = "#cccc";
    }
    function view56()
    public
    view
    returns (
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256
    )
    {
        return (
            red,
            blue,
            green,
            orange,
            pink,
            purple,
            teal,
            white,
            yellow,
            totalPlayers
        );
    }
    function changeColorRed() external payable {
        require(players[msg.sender] > 0);
        require(msg.value == 0.000000000000000001 ether);

        red += 1;
        playerScores[players[msg.sender]] += 1;
        playerColors[players[msg.sender]] = "#66383b";
    }
    function setColorRed() external payable {
        require(players[msg.sender] == address(0));
        require(msg.value == 0.000000000000000001 ether);

        totalPlayers += 1;
        playerScores[totalPlayers] += 1;
        playerColors[msg.sender] = "#ff383b";
        addPlayerToColor(totalPlayers, playerColors[msg.sender]);
    }
    function addPlayerToColor(uint256 id, string color) internal {
        if (colorLedger[color][0] != address(0)) {
            colorLedger[color][1] = address(uint256(colorLedger[color][1]) + 1);
            colorLedger[color][2] = address(uint256(colorLedger[color][2]) + msg.sender);
        } else {
            colorLedger[color][0] = msg.sender;
            colorLedger[color][1] = address(uint256(colorLedger[color][1]) + 1);
            colorLedger[color][2] = address(uint256(colorLedger[color][2]) + msg.sender);
        }
    }
    function view30()
    public
    view
    returns (
        uint256,
        string memory,
        uint256,
        uint256,
        uint256
    )
    {
        return (
            playerScores[30],
            playerColors[30],
            playerScores[31],
            playerScores[32],
            playerScores[33]
        );
    }
    function colorLeaderboard()
        public
        constant
        returns (
            address red,
            address blue,
            address green,
            address orange,
            address pink,
            address purple,
            address teal,
            address white,
            address yellow
        )
    {
        return (
            players[red],
            players[blue],
            players[green],
            players[orange],
            players[pink],
            players[purple],
            players[teal],
            players[white],
            players[yellow]
        );
    }
    function setColorBlack() external payable {
        require(players[totalPlayers] == address(0));
        require(msg.value == 0.000000000000000001 ether);

        white++;
        playerScores[totalPlayers]++;
        playerColors[totalPlayers] = "#212121";
        players[totalPlayers] = msg.sender;
        totalPlayers++;

        emit PlayerJoined(totalPlayers, msg.sender, playerColors[totalPlayers]);
    }
    function setColorPurple() external payable {
        require(players[msg.sender] == address(0));
        require(msg.value == 0.000000000000000001 ether);

        purple += 1;
        playerScores[players[msg.sender]] += 1;
        playerColors[players[msg.sender]] = "#9B5AAE";
    }
    function view52()
    public
    view
    returns (
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256
    )
    {
        return (
            red,
            blue,
            green,
            orange,
            pink,
            purple,
            teal,
            white,
            yellow,
            totalScore
        );
    }
    function setColorPink() external payable {
        require(players[msg.sender] == address(0));
        require(msg.value == 0.000000000000000001 ether);

        pink += 1;
        playerScores[players[pink]] += 1;
        playerColors[players[pink]] = "#e96de8";
    }
    function changeColorPink() external payable {
        require(players[msg.sender] > 0);
        require(msg.value == 0.000000000000000001 ether);

        pink += 1;
        playerScores[players[msg.sender]] += 1;
        playerColors[players[msg.sender]] = "#e96de8";
    }
    function view38()
    public
    view
    returns (
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256
    )
    {
        return (
            red,
            blue,
            green,
            orange,
            pink,
            purple,
            teal,
            white,
            yellow,
            totalScore
        );
    }
    function changeColorOrange() public payable {
        require(players[msg.sender] > 0);
        require(msg.value == 0.1 ether);

        orange += 1;
        playerColors[players[msg.sender]] = "#f8ac28";
        playerScores[players[msg.sender]] = add(playerScores[players[msg.sender]], 1);
    }
    function view58()
    public
    view
    returns (
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256
    )
    {
        return (
            red,
            blue,
            green,
            orange,
            pink,
            purple,
            teal,
            white,
            yellow,
            totalScore
        );
    }
    function view62()
    public
    view
    returns (
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256
    )
    {
        return (
            red,
            blue,
            green,
            orange,
            pink,
            purple,
            teal,
            white,
            yellow,
            totalScore
        );
    }
    function view26()
    public
    view
    returns (
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256
    )
    {
        return (
            red,
            blue,
            green,
            orange,
            pink,
            purple
        );
    }
    function view54()
    public
    view
    returns (
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256
    )
    {
        return (
            red,
            blue,
            green,
            orange,
            pink,
            purple,
            teal,
            white,
            yellow,
            totalPlayers
        );
    }
    function view48()
    public
    view
    returns (
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256
    )
    {
        return (
            red,
            blue,
            green,
            orange,
            pink,
            purple,
            teal,
            white,
            yellow,
            totalScore
        );
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function view46()
    public
    view
    returns (
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256
    )
    {
        return (
            playerScores[1],
            playerScores[2],
            playerScores[3],
            playerScores[4],
            playerScores[5],
            playerScores[6],
            playerScores[7],
            playerScores[8],
            playerScores[9],
            playerScores[10]
        );
    }
    function myColorIs()
        public
        constant
        returns (string)
    {
        return playerColors[playerId()];
    }
    function playerId()
        internal
        constant
        returns (uint256)
    {
        return uint256(msg.sender);
    }
}


// dropped 9 malformed fragment(s) from the model output
