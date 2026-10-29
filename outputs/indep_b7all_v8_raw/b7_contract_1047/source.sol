pragma solidity ^0.4.18;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract APISToken {
    using SafeMath for uint256;
    string constant public name = "APIST";
    string constant public symbol = "APIST";
    uint8 constant public decimals = 18;
    uint256 public totalSupply;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    address public owner;
    address public newOwner;
    mapping(address => WalletLockInfo) public lockedWalletInfo;
    mapping(address => bool) public manoContracts;
    struct WalletLockInfo {
      uint256 receiveUntilBlock;
      uint256 sendUntilBlock;
      bool receiveLocked;
      bool sendLocked;
    }
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed spender, uint256 value);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Burn(address indexed burner, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyManoContract() {
      require(manoContracts[msg.sender]);
      _;
    }
    event LogRegisterManoContract(address indexed manoContractAddress, bool isWhitelisted);

    function walletLockBoth(address _wallet, uint256 _lockDurationInBlocks) external onlyOwner {
      walletLock(_wallet, _lockDurationInBlocks, true, true);
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        require(_value <= balanceOf[_from]);
        require(_value <= allowance[_from][msg.sender]);

        balanceOf[_from] = balanceOf[_from].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);

        allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_value);

        Transfer(_from, _to, _value);
        return true;
    }
    function walletLockBothForever(address _wallet) external onlyOwner {
      walletLock(_wallet, 1, true, true);
    }
    function burn(uint256 _value) public {
        require(balanceOf[msg.sender] >= _value);
        require(_value <= totalSupply);

        balanceOf[msg.sender] -= _value;
        totalSupply -= _value;
        Burn(msg.sender, _value);
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool success) {
        uint oldValue = allowance[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowance[msg.sender][_spender] = 0;
        } else {
            allowance[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowance[msg.sender][_spender]);
        return true;
    }
    function transferAndLockForever(address _to, uint256 _value) public onlyOwner {
      require(super.transfer(_to, _value));
      walletLockBothForever(_to);
    }
    function walletLock(address _walletAddress, uint256 _untilBlock, bool _receiveLocked, bool _sendLocked) external onlyOwner {
      require(_walletAddress != address(0));
      if (_untilBlock > 0 && !_receiveLocked && !_sendLocked) {
        return;
      }

      lockedWalletInfo[_walletAddress] = WalletLockInfo({
        receiveUntilBlock: _untilBlock,
        sendUntilBlock: _untilBlock,
        receiveLocked: _receiveLocked,
        sendLocked: _sendLocked
      });

      if (_untilBlock > 0) {
        emit WalletLockEvent(_walletAddress, _untilBlock, _receiveLocked, _sendLocked);
      } else {
        emit WalletUnlockEvent(_walletAddress);
      }
    }
    function isWalletLocked_Receive(address _walletAddress) view public returns(bool, uint256) {
      require(_walletAddress != address(0));

      uint256 untilBlock = lockedWalletInfo[_walletAddress].receiveUntilBlock;
      bool locked = untilBlock > now && lockedWalletInfo[_walletAddress].receiveLocked == true;

      return (locked, untilBlock);
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function registerManoContract(address _manoContractAddress, bool _isWhitelisted) external onlyOwner {
      manoContracts[_manoContractAddress] = _isWhitelisted;
      emit LogRegisterManoContract(_manoContractAddress, _isWhitelisted);
    }
    function transferAndLockUntil(address _to, uint256 _value, uint256 _untilBlock) external onlyOwner {
      require(!isWalletLocked_Send(_to));
      super.transferAndLockUntil(_to, _value, _untilBlock);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
      require(_to != address(this));

      if (manoContracts[msg.sender] || manoContracts[_to]) {
        return super.transfer(_to, _value);
      } else {
        if (lockedWalletInfo[msg.sender].sendUntilBlock > now && lockedWalletInfo[msg.sender].sendLocked == true) {
          emit Transfer(msg.sender, _to, _value);
          return false;
        } else if (lockedWalletInfo[_to].receiveUntilBlock > now && lockedWalletInfo[_to].receiveLocked == true) {
          emit Transfer(msg.sender, _to, _value);
          return false;
        } else {
          return super.transfer(_to, _value);
        }
      }
    }
    function walletUnlock(address _wallet) external onlyOwner {
      walletLock(_wallet, 0, false, false);
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool success) {
        allowance[msg.sender][_spender] = allowance[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowance[msg.sender][_spender]);
        return true;
    }
    function isMyWalletLocked_Receive() external view returns(bool, uint256) {
      return isWalletLocked_Receive(msg.sender);
    }
    function isWalletLocked_Send(address _wallet) public view returns(bool, uint256) {
      if(_wallet == 0x0) revert();
      WalletLockInfo storage info = lockedWalletInfo[_wallet];
      if(info.sendUntilBlock > now && info.sendLocked == true) {
        return (true, info.sendUntilBlock);
      } else {
        return (false, info.sendUntilBlock);
      }
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        require(_newOwner != address(0));
        OwnershipTransferred(owner, _newOwner);
        newOwner = _newOwner;
    }
    function isMyWalletLocked_Send() external view returns(bool, uint256) {
      return isWalletLocked_Send(msg.sender);
    }
}

