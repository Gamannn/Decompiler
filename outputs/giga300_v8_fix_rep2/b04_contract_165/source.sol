pragma solidity ^0.4.24;

library SafeERC20 {
  function safeTransfer(ERC20Basic token, address to, uint256 value) internal {
    assert(token.transfer(to, value));
  }

  function safeTransferFrom(ERC20 token, address from, address to, uint256 value) internal {
    assert(token.transferFrom(from, to, value));
  }

  function safeApprove(ERC20 token, address spender, uint256 value) internal {
    assert(token.approve(spender, value));
  }
}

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

contract Rainbow {
    address public owner;
    mapping(uint => address) private _players;
    mapping(uint => string) private _colors;
    mapping(uint => uint) private _playerColors;
    uint private _currentPlayer;
    uint private _totalPlayers;
    uint private _red;
    uint private _orange;
    uint private _yellow;
    uint private _green;
    uint private _blue;
    uint private _indigo;
    uint private _violet;
    uint private _white;
    uint private _black;
    uint private _pink;
    uint private _purple;
    uint private _teal;
    event ColorChanged(
        address indexed player,
        string oldColor,
        string newColor
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function view28()
    external
    view
    returns (
        address winnerAddress,
        uint winnerScore,
        uint totalPlayers,
        uint red,
        uint orange,
        uint yellow,
        uint green,
        uint blue,
        uint indigo,
        uint violet,
        uint white,
        uint black,
        uint pink,
        uint purple,
        uint teal
    ) {
        winnerAddress = _players[0];
        winnerScore = _playerColors[0];

        totalPlayers = _totalPlayers;

        red = _red;
        orange = _orange;
        yellow = _yellow;
        green = _green;
        blue = _blue;
        indigo = _indigo;
        violet = _violet;
        white = _white;
        black = _black;
        pink = _pink;
        purple = _purple;
        teal = _teal;
    }
    function changeColorGreen() external payable {
        require(_playerColors[msg.sender] > 0);
        require(msg.value == 0.000000000000000001 ether);

        _green++;
        _playerColors[msg.sender]++;
        _colors[msg.sender] = "#67d75c";
        emit ColorChanged(msg.sender, _colors[msg.sender], "green");
    }
    function view70()
    public
    view
    returns (
        address winnerAddress,
        uint winnerScore,
        uint totalPlayers,
        string winnerName,
        string winnerColor,
        string winnerMessage
    )
    {
        winnerAddress = _players[_currentPlayer];
        winnerScore = _playerColors[_currentPlayer];

        totalPlayers = _totalPlayers;

        winnerName = _colors[_currentPlayer];
        winnerColor = _colors[(_currentPlayer + 1) % 15];
        winnerMessage = "Congratulations! You won the game!";
    }
    function setColorYellow() external payable {
        require(_playerColors[msg.sender] == 0);
        require(msg.value == 0.000000000000000001 ether);

        _yellow++;
        _playerColors[msg.sender]++;
        _colors[_playerColors[msg.sender]] = "#eade35";
        emit ColorChanged(msg.sender, _colors[_playerColors[msg.sender]-1], _colors[_playerColors[msg.sender]]);
    }
    function view36()
    external
    view
    returns (
        address winnerAddress,
        uint winnerScore,
        uint totalPlayers,
        uint red,
        uint orange,
        uint yellow,
        uint green,
        uint blue,
        uint indigo,
        uint violet,
        uint white,
        uint black,
        uint pink,
        uint purple,
        uint teal
    ) {
        winnerAddress = _players[0];
        winnerScore = _playerColors[0];

        totalPlayers = _totalPlayers;
        red = _red;
        orange = _orange;
        yellow = _yellow;
        green = _green;
        blue = _blue;
        indigo = _indigo;
        violet = _violet;
        white = _white;
        black = _black;
        pink = _pink;
        purple = _purple;
        teal = _teal;
    }
    function changeColorBlack() external payable {
        require(_playerColors[msg.sender] > 0);
        require(msg.value == 0.0001 ether);

        _black++;
        _playerColors[msg.sender]++;
        emit ColorChanged(msg.sender, _colors[uint(_colors["#212121"])], "#212121");
    }
    function setColorGreen() external payable {
        require(_playerColors[msg.sender] == 0);
        require(msg.value == 0.001 ether);

        _green++;
        _playerColors[msg.sender]++;
        _colors[_playerColors[msg.sender]] = "7d7c0";
        emit ColorChanged(msg.sender, _colors[_playerColors[msg.sender]-1], _colors[_playerColors[msg.sender]]);
    }
    function view64()
    public
    view
    returns (
        address winnerAddress,
        uint winnerAmount,
        uint totalPot,
        uint red,
        uint orange,
        uint yellow,
        uint green,
        uint blue,
        uint indigo,
        uint violet,
        uint white,
        uint black,
        uint pink,
        uint purple,
        uint teal
    ) {
        winnerAddress = _players[0];
        winnerAmount = _playerColors[0];
        totalPot = _red + _orange + _yellow + _green + _blue + _indigo + _violet + _white + _black + _pink + _purple + _teal;
        red = _red;
        orange = _orange;
        yellow = _yellow;
        green = _green;
        blue = _blue;
        indigo = _indigo;
        violet = _violet;
        white = _white;
        black = _black;
        pink = _pink;
        purple = _purple;
        teal = _teal;
    }
    function setColorTeal() external payable {
        require(_playerColors[msg.sender] == 0);
        require(msg.value == 0.001 ether);

        _teal++;
        _playerColors[msg.sender]++;
        _colors[_playerColors[msg.sender]] = "rgb(86,235,219)";
        emit ColorChanged(msg.sender, _colors[_playerColors[msg.sender]-1], _colors[_playerColors[msg.sender]]);
    }
    function view50()
    public
    view
    returns (
        address winnerAddress,
        uint winnerAmount,
        uint totalWinners,
        uint totalPrizePool,
        uint totalPlayers,
        uint red,
        uint orange,
        uint yellow,
        uint green,
        uint blue,
        uint indigo,
        uint violet,
        uint white,
        uint black,
        uint pink,
        uint purple,
        uint teal
    ) {

        return (
            _players[50],
            _playerColors[50],
            _totalPlayers,
            _totalPrizePool,
            _currentPlayer,
            _red,
            _orange,
            _yellow,
            _green,
            _blue,
            _indigo,
            _violet,
            _white,
            _black,
            _pink,
            _purple,
            _teal
        );
    }
    function view66()
    public
    view
    returns (
        address winnerAddress,
        uint winnerScore,
        uint totalPlayers,
        uint red,
        uint orange,
        uint yellow,
        uint green,
        uint blue,
        uint indigo,
        uint violet,
        uint white,
        uint black,
        uint pink,
        uint purple,
        uint teal
    )
    {
        winnerAddress = _players[0];
        winnerScore = _playerColors[0];

        totalPlayers = _totalPlayers;

        red = _red;
        orange = _orange;
        yellow = _yellow;
        green = _green;
        blue = _blue;
        indigo = _indigo;
        violet = _violet;
        white = _white;
        black = _black;
        pink = _pink;
        purple = _purple;
        teal = _teal;
    }
    function setColorBlue() external payable {
        require(_playerColors[msg.sender] == 0);
        require(msg.value == 0.001 ether);

        _blue++;
        _playerColors[msg.sender]++;
        _colors[_playerColors[msg.sender]] = "#476ef2";
        emit ColorChanged(msg.sender, _colors[_playerColors[msg.sender]-1], _colors[_playerColors[msg.sender]]);
    }
    function withdraw() external onlyOwner {
        owner.transfer(address(this).balance);
    }
    function view34()
    external
    view
    returns (
        address winnerAddress,
        uint winnerScore,
        uint totalPlayers,
        uint red,
        uint orange,
        uint yellow,
        uint green,
        uint blue,
        uint indigo,
        uint violet,
        uint white,
        uint black,
        uint pink,
        uint purple,
        uint teal
    ) {
        winnerAddress = _players[0];
        winnerScore = _playerColors[0];

        totalPlayers = _totalPlayers;

        red = _red;
        orange = _orange;
        yellow = _yellow;
        green = _green;
        blue = _blue;
        indigo = _indigo;
        violet = _violet;
        white = _white;
        black = _black;
        pink = _pink;
        purple = _purple;
        teal = _teal;
    }
    function changeColorYellow() external payable {
        require(_playerColors[msg.sender] > 0);

        require(msg.value == 0.000000000000000001 ether);

        _yellow++;
        _playerColors[msg.sender]++;
        emit ColorChanged(msg.sender, _colors[7], "#eade35");
    }
    function view44()
    external
    view
    returns (
        address winnerAddress,
        uint winnerScore,
        string winnerColor,
        uint totalPlayers,
        uint red,
        uint orange,
        uint yellow,
        uint green,
        uint blue,
        uint indigo,
        uint violet,
        uint white,
        uint black,
        uint pink,
        uint purple,
        uint teal
    ) {
        winnerAddress = _players[0];
        winnerScore = _playerColors[0];
        winnerColor = _colors[_playerColors[0]];
        totalPlayers = _totalPlayers;
        red = _red;
        orange = _orange;
        yellow = _yellow;
        green = _green;
        blue = _blue;
        indigo = _indigo;
        violet = _violet;
        white = _white;
        black = _black;
        pink = _pink;
        purple = _purple;
        teal = _teal;
    }
    function changeColorWhite() external payable {
        require(_playerColors[msg.sender] > 0);
        require(msg.value == 0.000000000000000001 ether);

        _white++;
        _playerColors[msg.sender]++;
        emit ColorChanged(msg.sender, _colors[6], "white");
        _colors[_playerColors[msg.sender]] = "white";
    }
    function setColorOrange() external payable {
        require(_playerColors[msg.sender] == 0);
        require(msg.value == 0.0001 ether);

        _orange++;
        _playerColors[msg.sender]++;
        emit ColorChanged(msg.sender, _colors[7], "orange");
        _colors[_playerColors[msg.sender]] = "orange";
    }
    function sendMessage(string message) external payable {
        require(_playerColors[msg.sender] > 0);

        if (_currentPlayer == 70) {
            _currentPlayer = 20;
        } else {
            _currentPlayer++;
        }

        _players[_currentPlayer] = msg.sender;
        _colors[_currentPlayer] = _colors[_currentPlayer].length > 0 ? _colors[_currentPlayer] : message;
    }
    function changeColorTeal() external payable {
        require(_playerColors[msg.sender] > 0);

        require(msg.value == 0.0001 ether);

        _teal++;

        _playerColors[msg.sender]++;

        emit ColorChanged(msg.sender, _colors[_playerColors[msg.sender]-1], "teal");
    }
    function changeColorPurple() external payable {
        require(_playerColors[msg.sender] > 0);
        require(msg.value == 0.000000000000000001 ether);

        _violet++;
        _playerColors[msg.sender]++;
        _colors[_playerColors[msg.sender]] = "violet";
        emit ColorChanged(msg.sender, _colors[_playerColors[msg.sender]-1], _colors[_playerColors[msg.sender]]);
    }
    function view42()
    public
    view
    returns (
        address winnerAddress,
        uint winnerAmount,
        uint totalPot,
        uint red,
        uint orange,
        uint yellow,
        uint green,
        uint blue,
        uint indigo,
        uint violet,
        uint white,
        uint black,
        uint pink,
        uint purple,
        uint teal
    ) {
        winnerAddress = _players[0];
        winnerAmount = _playerColors[0] * 1 finney;
        totalPot = _playerColors[1] * 1 finney + _playerColors[2] * 1 finney +
                   _playerColors[3] * 1 finney + _playerColors[4] * 1 finney +
                   _playerColors[5] * 1 finney + _playerColors[6] * 1 finney +
                   _playerColors[7] * 1 finney + _playerColors[8] * 1 finney +
                   _playerColors[9] * 1 finney + _playerColors[10] * 1 finney +
                   _playerColors[11] * 1 finney + _playerColors[12] * 1 finney +
                   _playerColors[13] * 1 finney + _playerColors[14] * 1 finney +
                   _playerColors[15] * 1 finney;
        red = _playerColors[1];
        orange = _playerColors[2];
        yellow = _playerColors[3];
        green = _playerColors[4];
        blue = _playerColors[5];
        indigo = _playerColors[6];
        violet = _playerColors[7];
        white = _playerColors[8];
        black = _playerColors[9];
        pink = _playerColors[10];
        purple = _playerColors[11];
        teal = _playerColors[12];
    }
    function view24()
    public
    view
    returns (
        address winnerAddress,
        uint winnerScore,
        uint totalPlayers,
        string winnerName,
        string winnerColor,
        uint red,
        uint orange,
        uint yellow,
        uint green,
        uint blue,
        uint indigo,
        uint violet,
        uint white,
        uint black,
        uint pink,
        uint purple,
        uint teal
    ) {

        return (
            _players[24],
            _playerColors[24],
            _totalPlayers,
            _colors[24],
            _colors[_playerColors[24]],
            _red,
            _orange,
            _yellow,
            _green,
            _blue,
            _indigo,
            _violet,
            _white,
            _black,
            _pink,
            _purple,
            _teal
        );
    }
    function changeColorBlue() external payable {
        require(_playerColors[msg.sender] > 0);

        require(msg.value == 0.000000000000000001 ether);

        _blue++;

        _playerColors[msg.sender]++;

        emit ColorChanged(
            msg.sender,
            _colors[_playerColors[msg.sender]-1],
            "#476ef2"
        );
    }
    function view60()
    public
    view
    returns (
        address winnerAddress,
        uint winnerAmount,
        uint totalPot,
        uint red,
        uint orange,
        uint yellow,
        uint green,
        uint blue,
        uint indigo,
        uint violet,
        uint white,
        uint black,
        uint pink,
        uint purple,
        uint teal
    ) {
        winnerAddress = _players[0];
        winnerAmount = _playerColors[0];

        totalPot = _red + _orange + _yellow + _green + _blue + _indigo +
                   _violet + _white + _black + _pink + _purple + _teal;

        red = _red;
        orange = _orange;
        yellow = _yellow;
        green = _green;
        blue = _blue;
        indigo = _indigo;
        violet = _violet;
        white = _white;
        black = _black;
        pink = _pink;
        purple = _purple;
        teal = _teal;
    }
    function setColorWhite() external payable {
        require(_playerColors[msg.sender] == 0);
        require(msg.value == 0.000000000000000001 ether);

        _white++;
        _playerColors[msg.sender]++;
        emit ColorChanged(msg.sender, _colors[_playerColors[msg.sender]], "#cece");
        _colors[_playerColors[msg.sender]] = "#cece";
    }
    function view56()
    public
    view
    returns (
        address winnerAddress,
        uint winnerScore,
        uint totalPlayers,
        string winnerColor,
        string currentColor,
        string currentMessage
    )
    {
        return (
            _players[_currentPlayer],
            _playerColors[_currentPlayer],
            _totalPlayers,
            _colors[_playerColors[_currentPlayer]],
            _colors[_currentPlayer],
            _messages[_currentPlayer]
        );
    }
    function changeColorRed() external payable {
        require(_playerColors[msg.sender] > 0);
        require(msg.value == 0.000000000000000001 ether);

        _orange++;
        _playerColors[msg.sender]++;
        emit ColorChanged(msg.sender, _colors[6], "red");
        _colors[_playerColors[msg.sender]] = "red";
    }
    function setColorRed() external payable {
        require(_playerColors[msg.sender] == 0);
        require(msg.value == 0.0001 ether);

        _red++;
        _playerColors[msg.sender]++;
        _colors[_playerColors[msg.sender]] = "red";
        emit ColorChanged(msg.sender, "", _colors[_playerColors[msg.sender]]);
    }
    function view30()
    public
    view
    returns (
        address winnerAddress,
        uint winnerScore,
        uint totalPlayers,
        uint red,
        uint orange,
        uint yellow,
        uint green,
        uint blue,
        uint indigo,
        uint violet,
        uint white,
        uint black,
        uint pink,
        uint purple,
        uint teal
    ) {
        winnerAddress = _players[0];
        winnerScore = _playerColors[0];

        totalPlayers = _totalPlayers;

        red = _red;
        orange = _orange;
        yellow = _yellow;
        green = _green;
        blue = _blue;
        indigo = _indigo;
        violet = _violet;
        white = _white;
        black = _black;
        pink = _pink;
        purple = _purple;
        teal = _teal;
    }
    function colorLeaderboard()
        external
        view
        returns (
            uint red,
            uint orange,
            uint yellow,
            uint green,
            uint blue,
            uint indigo,
            uint violet,
            uint white,
            uint black,
            uint pink,
            uint purple,
            uint teal
        )
    {
        return (
            _playerColors[msg.sender],
            _red,
            _orange,
            _yellow,
            _green,
            _blue,
            _indigo,
            _violet,
            _white,
            _black,
            _pink,
            _purple,
            _teal
        );
    }
    function setColorBlack() external payable {
        require(_playerColors[msg.sender] == 0);
        require(msg.value == 0.000000000000000001 ether);

        _black++;
        _playerColors[msg.sender]++;
        _colors[_playerColors[msg.sender]] = "#212121";
        emit ColorChanged(msg.sender, _colors[_playerColors[msg.sender]-1], _colors[_playerColors[msg.sender]]);
    }
    function setColorPurple() external payable {
        require(_playerColors[msg.sender] == 0);
        require(msg.value == 0.001 ether);

        _violet++;
        _playerColors[msg.sender]++;
        _colors[_playerColors[msg.sender]] = "#9B5Aea";
        emit ColorChanged(msg.sender, _colors[_playerColors[msg.sender]-1], _colors[_playerColors[msg.sender]]);
    }
    function view52()
    public
    view
    returns (
        address winnerAddress,
        uint winnerScore,
        uint totalPlayers,
        uint red,
        uint orange,
        uint yellow,
        uint green,
        uint blue,
        uint indigo,
        uint violet,
        uint white,
        uint black,
        uint pink,
        uint purple,
        uint teal
    ) {
        winnerAddress = _players[0];
        winnerScore = _playerColors[0];

        totalPlayers = _totalPlayers;

        red = _red;
        orange = _orange;
        yellow = _yellow;
        green = _green;
        blue = _blue;
        indigo = _indigo;
        violet = _violet;
        white = _white;
        black = _black;
        pink = _pink;
        purple = _purple;
        teal = _teal;
    }
    function setColorPink() external payable {
        require(_playerColors[msg.sender] == 0);
        require(msg.value == 0.001 ether);

        _pink++;
        _playerColors[msg.sender]++;
        _colors[_playerColors[msg.sender]] = "#e96de8";
        emit ColorChanged(msg.sender, _colors[_playerColors[msg.sender]-1], _colors[_playerColors[msg.sender]]);
    }
    function changeColorPink() external payable {
        require(_playerColors[msg.sender] > 0);
        require(msg.value == 0.000000000000000001 ether);

        _pink++;
        _playerColors[msg.sender]++;
        emit ColorChanged(msg.sender, _colors[7], "pink");
    }
    function view22()
    public
    view
    returns (
        address winnerAddress,
        uint winnerScore,
        uint totalPlayers,
        uint red,
        uint orange,
        uint yellow,
        uint green,
        uint blue,
        uint indigo,
        uint violet,
        uint white,
        uint black,
        uint pink,
        uint purple,
        uint teal
    ) {
        winnerAddress = _players[0];
        winnerScore = _playerColors[0];

        totalPlayers = _totalPlayers;

        red = _red;
        orange = _orange;
        yellow = _yellow;
        green = _green;
        blue = _blue;
        indigo = _indigo;
        violet = _violet;
        white = _white;
        black = _black;
        pink = _pink;
        purple = _purple;
        teal = _teal;
    }
    function view38()
    public
    view
    returns (
        address winnerAddress,
        uint winnerScore,
        uint totalPlayers,
        uint red,
        uint orange,
        uint yellow,
        uint green,
        uint blue,
        uint indigo,
        uint violet,
        uint white,
        uint black,
        uint pink,
        uint purple,
        uint teal
    )
    {
        return (
            _players[(_currentPlayer + 1) % _totalPlayers],
            _playerColors[(_currentPlayer + 1) % _totalPlayers],
            _totalPlayers - 1,
            _red,
            _orange,
            _yellow,
            _green,
            _blue,
            _indigo,
            _violet,
            _white,
            _black,
            _pink,
            _purple,
            _teal
        );
    }
    function view40()
    public
    view
    returns (
        address winnerAddress,
        address runnerUpAddress,
        uint totalPlayers,
        uint red,
        uint orange,
        uint yellow,
        uint green,
        uint blue,
        uint indigo,
        uint violet,
        uint white,
        uint black,
        uint pink,
        uint purple,
        uint teal
    ) {
        winnerAddress = _players[1];
        runnerUpAddress = _players[2];

        totalPlayers = _totalPlayers;

        red = _red;
        orange = _orange;
        yellow = _yellow;
        green = _green;
        blue = _blue;
        indigo = _indigo;
        violet = _violet;
        white = _white;
        black = _black;
        pink = _pink;
        purple = _purple;
        teal = _teal;
    }
    function changeColorOrange() external payable {
        require(_playerColors[msg.sender] > 0);
        require(msg.value == 0.000000000000000001 ether);

        _orange++;
        _playerColors[msg.sender]++;
        emit ColorChanged(msg.sender, _colors[7], "orange");
        _colors[7] = "#f8ac28";
    }
    function view58()
    public
    view
    returns (
        address winnerAddress,
        uint winnerAmount,
        uint totalPot,
        uint red,
        uint orange,
        uint yellow,
        uint green,
        uint blue,
        uint indigo,
        uint violet,
        uint white,
        uint black,
        uint pink,
        uint purple,
        uint teal
    ) {
        winnerAddress = _players[0];
        winnerAmount = _playerColors[0] * 1 finney;
        totalPot = this.balance - winnerAmount;
        red = _red;
        orange = _orange;
        yellow = _yellow;
        green = _green;
        blue = _blue;
        indigo = _indigo;
        violet = _violet;
        white = _white;
        black = _black;
        pink = _pink;
        purple = _purple;
        teal = _teal;
    }
    function view68()
    external
    view
    returns (
        address winnerAddress,
        uint winnerAmount,
        uint totalPot,
        uint red,
        uint orange,
        uint yellow,
        uint green,
        uint blue,
        uint indigo,
        uint violet,
        uint white,
        uint black,
        uint pink,
        uint purple,
        uint teal
    ) {
        winnerAddress = _players[0];
        winnerAmount = _playerColors[0] * 1 finney;
        totalPot = address(this).balance - winnerAmount;
        red = _red;
        orange = _orange;
        yellow = _yellow;
        green = _green;
        blue = _blue;
        indigo = _indigo;
        violet = _violet;
        white = _white;
        black = _black;
        pink = _pink;
        purple = _purple;
        teal = _teal;
    }
    function view62()
    public
    view
    returns (
        address winnerAddress,
        uint winnerScore,
        uint totalPlayers,
        string winnerColor,
        string secondPlaceColor,
        string thirdPlaceColor
    )
    {
        return (
            _players[_currentPlayer],
            _playerColors[_currentPlayer],
            _totalPlayers,
            _colors[_playerColors[_currentPlayer]],
            _colors[_playerColors[(_currentPlayer + 1) % _totalPlayers]],
            _colors[_playerColors[(_currentPlayer + 2) % _totalPlayers]]
        );
    }
    function view26()
    public
    view
    returns (
        address winnerAddress,
        uint winnerScore,
        uint totalPlayers,
        uint red,
        uint orange,
        uint yellow,
        uint green,
        uint blue,
        uint indigo,
        uint violet,
        uint white,
        uint black,
        uint pink,
        uint purple,
        uint teal
    ) {
        winnerAddress = _players[0];
        winnerScore = _playerColors[0];

        totalPlayers = _totalPlayers;
        red = _red;
        orange = _orange;
        yellow = _yellow;
        green = _green;
        blue = _blue;
        indigo = _indigo;
        violet = _violet;
        white = _white;
        black = _black;
        pink = _pink;
        purple = _purple;
        teal = _teal;
    }
    function view32()
    external
    view
    returns (
        address winnerAddress,
        uint winnerScore,
        string winnerColor,
        uint red,
        uint orange,
        uint yellow,
        uint green,
        uint blue,
        uint indigo,
        uint violet,
        uint white,
        uint black,
        uint pink,
        uint purple,
        uint teal
    ) {
        winnerAddress = _players[0];
        winnerScore = _playerColors[0];
        winnerColor = _colors[_playerColors[0]];
        red = _red;
        orange = _orange;
        yellow = _yellow;
        green = _green;
        blue = _blue;
        indigo = _indigo;
        violet = _violet;
        white = _white;
        black = _black;
        pink = _pink;
        purple = _purple;
        teal = _teal;
    }
    function view54()
    public
    view
    returns (
        address winnerAddress,
        uint winnerScore,
        uint totalPlayers,
        string redName,
        uint redScore,
        string orangeName,
        uint orangeScore,
        string yellowName,
        uint yellowScore,
        string greenName,
        uint greenScore,
        string blueName,
        uint blueScore,
        string indigoName,
        uint indigoScore,
        string violetName,
        uint violetScore,
        string whiteName,
        uint whiteScore,
        string blackName,
        uint blackScore,
        string pinkName,
        uint pinkScore,
        string purpleName,
        uint purpleScore,
        string tealName,
        uint tealScore
    )
    {
        return (
            _players[1],
            _red,
            _totalPlayers,
            _colors[1],
            _red,
            _colors[2],
            _orange,
            _colors[3],
            _yellow,
            _colors[4],
            _green,
            _colors[5],
            _blue,
            _colors[6],
            _indigo,
            _colors[7],
            _violet,
            _colors[8],
            _white,
            _colors[9],
            _black,
            _colors[10],
            _pink,
            _colors[11],
            _purple,
            _colors[12],
            _teal
        );
    }
    function view48()
    public
    view
    returns (
        address winnerAddress,
        uint winnerAmount,
        uint totalPlayers,
        uint red,
        uint orange,
        uint yellow,
        uint green,
        uint blue,
        uint indigo,
        uint violet,
        uint white,
        uint black,
        uint pink,
        uint purple,
        uint teal
    )
    {
        winnerAddress = _players[0];
        winnerAmount = _playerColors[0];

        totalPlayers = _totalPlayers;

        red = _red;
        orange = _orange;
        yellow = _yellow;
        green = _green;
        blue = _blue;
        indigo = _indigo;
        violet = _violet;
        white = _white;
        black = _black;
        pink = _pink;
        purple = _purple;
        teal = _teal;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function view46()
    external
    view
    returns (
        address winnerAddress,
        uint winnerScore,
        uint totalPlayers,
        uint red,
        uint orange,
        uint yellow,
        uint green,
        uint blue,
        uint indigo,
        uint violet,
        uint white,
        uint black,
        uint pink,
        uint purple,
        uint teal
    ) {
        winnerAddress = _players[0];
        winnerScore = _playerColors[0];

        totalPlayers = _totalPlayers;

        red = _red;
        orange = _orange;
        yellow = _yellow;
        green = _green;
        blue = _blue;
        indigo = _indigo;
        violet = _violet;
        white = _white;
        black = _black;
        pink = _pink;
        purple = _purple;
        teal = _teal;
    }
    function myColorIs() external view returns (string) {
        return _colors[_playerColors[msg.sender]];
    }
}

