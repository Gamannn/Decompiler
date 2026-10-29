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

interface IAuthority {

    function canCall(
        address sender,
        address delegate,
        bytes4 selector
    ) external view returns (bool);
}

interface Controller {
    function onTransferHook(address from, address to, uint256 amount, bytes data) external returns(bool);
    function onMintHook(address to, uint256 amount, bytes data) external returns(bool);
    function onBurnHook(address from, uint256 amount, bytes data) external returns(bool);
}

interface IERC223Receiver {
    function tokenFallback(address from, uint256 value, bytes data) external;
}

interface IERC20 {
    function totalSupply() external view returns (uint256);

    function balanceOf(address account) external view returns (uint256);

    function transfer(address recipient, uint256 amount) external returns (bool);

    function allowance(address owner, address spender) external view returns (uint256);

    function approve(address spender, uint256 amount) external returns (bool);

    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

interface ApproveAndCallFallBack {
    function receiveApproval(address from, uint256 amount, address token, bytes data) external;
}

contract Token {
    using SafeMath for uint256;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    address public authority;
    address public owner;
    bool public stopped = false;
    mapping (address => mapping (address => bool)) public trusted;
    string public symbol;
    uint256 public decimals;
    string public name;
    address public controller;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(
      address indexed owner,
      address indexed spender,
      uint256 value
    );
    modifier onlyPayloadSize(uint numwords) {
       require(msg.data.length == numwords * 32 + 4);
       _;
    }
    modifier onlyAuthorized {
        require(allowedToAct(msg.sender));
        _;
    }
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier whenNotStopped {
        require(!stopped);
        _;
    }
    modifier whenStopped {
        require(stopped);
        _;
    }
    event LogTrusted(address indexed who, address indexed target, bool canTrust);
    event Pull(address indexed from, address indexed to, uint256 value);

    function allowedToAct(address who) view internal returns(bool) {
        return msg.sender == who || trusted[owner][who] || trusted[controller][who];
    }
    function trust(address who, bool canTrust) external whenNotStopped {
        trusted[msg.sender][who] = canTrust;
        emit LogTrusted(msg.sender, who, canTrust);
    }
    function stop() onlyAuthorized public {
        emit Stop(msg.sender, msg.sig, msg.data);
        stopped = true;
    }
    function approve(address _spender, uint256 _value) public whenNotStopped returns (bool success) {
        require(checkInterface(_spender));
        require(controller.call(bytes4(keccak256("approve(address,uint256)")), _spender, _value));
        return super.approve(_spender, _value);
    }
    function checkInterface(address _contract) view internal returns(bool) {
        if (_contract == 0) {
            return false;
        }
        uint size;
        assembly { size := extcodesize(_contract) }
        return size > 0;
    }
    function setOwner(address newOwner) external onlyAuthorized {
        owner = newOwner;
        emit OwnerChanged(owner);
    }
    function ownerChanged(address newOwner) external;
    function transferFrom(
        address _from,
        address _to,
        uint256 _value
    )
        public
        whenNotStopped
        returns (bool success)
    {
        require(checkAllowance(controller, _from, _to, _value));
        return super.transferFrom(_from, _to, _value);
    }
    function checkAllowance(address controller, address from, address to, uint256 amount) view internal returns(bool) {
        return Controller(controller).allowTransfer(from, to, amount);
    }
    function changeController(address newController) external {
        require(controller == msg.sender);
        controller = newController;
    }
    function mint(address _to, uint256 _amount) public onlyAuthorized whenNotStopped {
        super.mint(_to, _amount);
    }
    function burn(uint256 amount) external {
        _burn(msg.sender, amount);
    }
    function _burn(address who, uint256 value) internal whenNotStopped {
        super._burn(who, value);
    }
    function transferFrom(
        address _from,
        address _to,
        uint256 _value,
        bytes _data,
        string _custom_fallback
    )
        public
        returns (bool success)
    {
        require(isContract(_to));

        if (!super.transferFrom(_from, _to, _value)) revert();

        if (isContract(_to)) {
            IERC223Receiver receiver = IERC223Receiver(_to);

            receiver.tokenFallback(_from, _value, _data);
        }

        emit Transfer(_from, _to, _value, _data, _custom_fallback);

        return true;
    }
    function isContract(address _addr) view internal returns (bool is_contract) {
        uint length;
        assembly {

            length := extcodesize(_addr)
        }
        return (length > 0);
    }
    function setName(string _name) onlyAuthorized public {
        name = _name;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function setAuthority(address newAuthority) external onlyAuthorized {
        authority = newAuthority;
        emit AuthorityChanged(newAuthority);
    }
    function burn(address who, uint256 amount) external onlyAuthorized whenNotStopped {
        super.burn(who, amount);
    }
    function mint(uint256 amount) external {
        doMint(msg.sender, amount);
    }
    function doMint(address to, uint256 amount) internal whenNotStopped {
        super.doMint(to, amount);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        return doTransfer(msg.sender, _to, _value);
    }
    function doTransfer(address _from, address _to, uint256 _value) internal returns (bool success) {
        require(_to != address(0));

        uint256 fee = 0;
        if (isContract(controller)) {
            fee = IHook(controller).onTransfer(_from, _to, _value);
        }

        bool ok = super.doTransfer(_from, _to, _value.sub(fee));
        if (!ok) return false;

        if (fee > 0) {
            IERC20Token(__self()).push(controller, fee);
            emit Transfer(_from, controller, fee);
        }

        return true;
    }
    function transferFrom(
        address _from,
        address _to,
        uint256 _value,
        bytes _data
    )
        public
        returns (bool success)
    {
        require(isContract(_to));

        if (!super.transferFrom(_from, _to, _value)) {
            revert();
        }

        IERC223Receiver receiver = IERC223Receiver(_to);

        receiver.tokenFallback(_from, _value, _data);

        emit Transfer(_from, _to, _value, _data);

        return true;
    }
    function push(address _to, uint256 _value) external {
        doPush(_to, _value, msg.sender);
    }
    function doPush(address _to, uint256 _value, address _from) internal returns(bool success) {
        require(isContract(controller));
        require(Controller(controller).onPullCheck(_from, _to, _value));

        success = super.push(_to, _value);

        if (!success) {
            success = super.pull(_to, _value);
        }

        if (success) {
            emit TokenFallback(_to, _value);
        }
    }
    function move(address _from, address _to, uint256 _value) external whenNotStopped {
        doMove(_from, _to, _value);
    }
    function doMove(address _from, address _to, uint256 _value) internal returns(bool success) {
        require(balanceOf(_from) >= _value);
        return super.move(_from, _to, _value);
    }
    function transfer(address _to, uint256 _value, bytes _data) external returns (bool success) {
        return transfer(_to, _value, _data, "");
    }
    function start() onlyAuthorized public payable {
        emit Transfer(this, msg.sender, msg.value, msg.data, msg.sig);
        stopped = false;
    }
    function approveAndCall(address _spender, uint256 _value, bytes _data) public returns (bool success) {
        require(approve(_spender, _value));
        ApproveAndCallFallBack(_spender).receiveApproval(msg.sender, _value, this, _data);
        return true;
    }
    function allowance(
      address _owner,
      address _spender
     )
      public
      view
      returns (uint256)
    {
      return allowed[_owner][_spender];
    }
    function claimTokens(address token) external {
        require(msg.sender == controller);
        if (token == address(0)) {
            controller.transfer(address(this).balance);
            return;
        }
        ERC20 erc20Token = ERC20(token);
        uint256 amount = erc20Token.balanceOf(this);
        erc20Token.transfer(controller, amount);
        emit TokensClaimed(token, amount);
    }
    function pull(address _to, uint256 _value) external {
        doPull(_to, _value, msg.sender);
    }
    function doPull(address _to, uint256 _value, address _from) internal returns(bool success) {
        require(isContract(controller));
        require(Controller(controller).pullAllowed(_from, _to, _value));

        success = super.pull(_to, _value);

        if (success) {
            emit Pull(_from, _to, _value);
        }
    }
    function transfer(address to, uint256 value, bytes data, string note) public returns (bool success) {
        return transferInternal(msg.sender, to, value, data, note);
    }
    function transferInternal(address from, address to, uint256 value, bytes data, string note) internal returns (bool success) {
        require(to != address(0));

        require(isContract(to));

        balances[from] = balances[from].sub(value);

        emit Transfer(from, to, value, data, note);

        return true;
    }
}

