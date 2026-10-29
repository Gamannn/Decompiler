pragma solidity ^0.4.18;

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

contract ERC20BasicInterface {
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract OwnableInterface {
    address public owner;
    address public newOwner;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyNewOwner() {
        require(msg.sender == newOwner);
        _;
    }
    function changeOwner(address _newOwner) onlyOwner public {
        newOwner = _newOwner;
    }
    function acceptOwnership() onlyNewOwner public {
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
}

contract PausableInterface {
    bool public paused;
    event Pause();
    event Unpause();
    modifier whenNotPaused() {
        require(!paused);
        _;
    }
    modifier whenPaused() {
        require(paused);
        _;
    }
    function pause() onlyOwner whenNotPaused public {
        paused = true;
        emit Pause();
    }
    function unpause() onlyOwner whenPaused public {
        paused = false;
        emit Unpause();
    }
}

contract BurnableTokenContract {
    using SafeMath for uint256;
    address public owner;
}

contract StandardTokenInterface is ERC20BasicInterface, OwnableInterface, PausableInterface {
    using SafeMath for uint256;
    using Roles for Roles.Role;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) internal allowed;
    uint256 public totalSupply_;
    Roles.Role private controllers;
    event Approval(
        address indexed owner,
        address indexed spender,
        uint256 value
    );
    event Mint(address indexed to, uint256 amount);
    event MintFinished();
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Pause();
    event Unpause();
    modifier onlyControllers() {
        require(isController(msg.sender));
        _;
    }
    modifier canMint() {
        require(!paused());
        _;
    }
    modifier hasMintPermission() {
        require(msg.sender == owner() || isController(msg.sender));
        _;
    }
    modifier canPause() {
        require(msg.sender == owner() || isController(msg.sender));
        _;
    }
    modifier canUnpause() {
        require(msg.sender == owner() || isController(msg.sender));
        _;
    }

    function totalSupply() public view returns (uint256) {
        return totalSupply_;
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) public whenNotPaused returns (bool) {
        return super.transfer(_to, _value);
    }
    function transferFrom(address _from, address _to, uint256 _value) public whenNotPaused returns (bool) {
        return super.transferFrom(_from, _to, _value);
    }
    function approve(address _spender, uint256 _value) public whenNotPaused returns (bool) {
        return super.approve(_spender, _value);
    }
    function increaseApproval(
        address _spender,
        uint256 _addedValue
    )
    public
    whenNotPaused
    returns (bool success)
    {
        return super.increaseApproval(_spender, _addedValue);
    }
    function decreaseApproval(
        address _spender,
        uint256 _subtractedValue
    )
    public
    whenNotPaused
    returns (bool success)
    {
        return super.decreaseApproval(_spender, _subtractedValue);
    }
    function mint(address _to, uint256 _amount) hasMintPermission canMint public returns (bool) {
        totalSupply_ = totalSupply_.add(_amount);
        balances[_to] = balances[_to].add(_amount);
        emit Mint(_to, _amount);
        emit Transfer(address(0), _to, _amount);
        return true;
    }
    function finishMinting() onlyOwner canMint public returns (bool) {
        emit MintFinished();
        return true;
    }
    function pause() onlyOwner canPause public returns (bool) {
        return super.pause();
    }
    function unpause() onlyOwner canUnpause public returns (bool) {
        return super.unpause();
    }
    function addController(address _controller) onlyOwner public {
        controllers.add(_controller);
    }
    function removeController(address _controller) onlyOwner public {
        controllers.remove(_controller);
    }
    function isController(address _addr) view public returns (bool) {
        return controllers.has(_addr);
    }
    function name() public view returns (string) {
        return "Education";
    }
    function decimals() public view returns (uint8) {
        return 8;
    }
    function burn(uint256 _value) public whenNotPaused {
        super.burn(_value);
    }
    function finalize() onlyOwner public {
        paused = true;
    }
    function motd() public view returns (string) {
        return messageOfTheDay;
    }
    function setMotd(string _motd) public {
        require(msg.sender == owner);
        MotdInterface(motd).setMotd(_motd);
    }
    function claimTokens(ERC20BasicInterface _token, address _to) onlyOwner public returns (bool) {
        uint256 balance = _token.balanceOf(this);
        return _token.transfer(_to, balance);
    }
    function acceptOwnership() public onlyNewOwner {
        owner = newOwner;
    }
    function controllerApprove(address _spender, address _who, uint256 _value) public {
        emit Approval(_who, _spender, _value);
    }
    function setController(address _controller) public onlyOwner {
        require(!paused);
        StandardTokenInterface(controller).removeController(owner);
        controller = _controller;
    }
    function symbol() public view returns (string) {
        return "EDU";
    }
    function controllerTransfer(address _to, address _token, uint256 _amount) public {
        assert(_token == address(this));
        emit Transfer(_token, _to, _amount);
    }
    function changeOwner(address _newOwner) onlyOwner public {
        owner = _newOwner;
    }
    function finalized() public view returns (bool) {
        return !paused;
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
        return StandardTokenInterface(allowed[_owner][_spender]);
    }
    function controller() public view returns (OwnableInterface) {
        return OwnableInterface(controller_);
    }
}

contract BurnableToken is StandardTokenInterface {
    using SafeMath for uint256;

    string public constant NAME = "Burnable Token";
    string public constant SYMBOL = "BURN";
    uint8 public constant DECIMALS = 8;
    uint256 public constant INITIAL_SUPPLY = 10000 * (10 ** uint256(DECIMALS));

    mapping (address => bool) public minted;

    modifier canMint() {
        require(!minted[msg.sender]);
        _;
    }

    constructor() public {
        totalSupply_ = INITIAL_SUPPLY;
        balances[msg.sender] = INITIAL_SUPPLY;
        minted[msg.sender] = true;
        emit Transfer(address(0), msg.sender, INITIAL_SUPPLY);
    }

    function burn(uint256 _value) public {
        require(_value > 0);

        address burner = msg.sender;
        totalSupply_ = totalSupply_.sub(_value);
        balances[burner] = balances[burner].sub(_value);
        emit Transfer(burner, address(0), _value);
    }
}

