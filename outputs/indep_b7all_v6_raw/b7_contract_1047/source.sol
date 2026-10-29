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

contract APIS {
    using SafeMath for uint256;
    string public constant name = "APIS";
    string public constant symbol = "APIS";
    uint8 public constant decimals = 18;
    uint256 public totalSupply = 100000000000000000000000000;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    address public owner;
    address public newOwner;
    mapping(address => WalletLockInfo) public lockedWalletInfo;
    mapping(address => bool) public manoContracts;
    struct WalletLockInfo {
      uint256 lockUntilBlock;
      bool receiveLocked;
      bool sendLocked;
    }
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event OwnershipTransferred(address indexed _from, address indexed _to);
    event Burn(address indexed burner, uint256 value);
    event WalletLocked(address indexed walletAddress, uint256 lockUntilBlock, bool receiveLocked, bool sendLocked);
    event WalletUnlocked(address indexed walletAddress);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyManoContract() {
      require(manoContracts[msg.sender]);
      _;
    }
    event ManoContractRegistered(address indexed contractAddress, bool isManoContract);

    function walletLockBoth(address walletAddress, uint256 lockUntilBlock) external onlyOwner {
      walletLock(walletAddress, lockUntilBlock, true, true);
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

      emit Transfer(_from, _to, _value);
      return true;
    }
    function walletLockBothForever(address walletAddress) external onlyOwner {
      walletLock(walletAddress, 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF, true, true);
    }
    function burn(uint256 _value) public {
        require(_value <= balanceOf[msg.sender]);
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
    function transferAndLockForever(address _to, uint256 _value) external onlyOwner {
      require(transferAndLock(_to, _value));
      walletLockBothForever(_to);
    }
    function transferAndLock(address _to, uint256 _value) internal returns(bool success) {
      require(_to != address(this));

      if (manoContracts[msg.sender] || manoContracts[_to]) {
        return super.transferAndLock(_to, _value);
      } else {
        if (lockedWalletInfo[msg.sender].lockUntilBlock > now && lockedWalletInfo[msg.sender].sendLocked == true) {
          emit WalletUnlocked(msg.sender);
        }

        if (lockedWalletInfo[_to].lockUntilBlock > now && lockedWalletInfo[_to].receiveLocked == true) {
          emit WalletUnlocked(_to);
        }

        return super.transferAndLock(_to, _value);
      }
    }
    function walletLock(address walletAddress, uint256 lockUntilBlock, bool receiveLocked, bool sendLocked) external onlyOwner {
      require(walletAddress != 0);

      WalletLockInfo storage info = lockedWalletInfo[walletAddress];
      info.lockUntilBlock = lockUntilBlock;
      info.receiveLocked = receiveLocked;
      info.sendLocked = sendLocked;

      if(lockUntilBlock > 0) {
        emit WalletLocked(walletAddress, lockUntilBlock, receiveLocked, sendLocked);
      } else {
        emit WalletUnlocked(walletAddress);
      }
    }
    function isWalletLocked_Receive(address walletAddress) public view returns(bool, uint256) {
      require(walletAddress != address(0));
      bool receiveLocked = false;
      if (lockedWalletInfo[walletAddress].lockUntilBlock > now && lockedWalletInfo[walletAddress].receiveLocked == true) {
        receiveLocked = true;
      }
      return (receiveLocked, lockedWalletInfo[walletAddress].lockUntilBlock);
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function registerManoContract(address contractAddress, bool isManoContract) external onlyOwner {
      manoContracts[contractAddress] = isManoContract;
      emit ManoContractRegistered(contractAddress, isManoContract);
    }
    function transferAndLockUntil(address _to, uint256 _value, uint256 _lockUntilBlock) external onlyOwner {
      require(_to != address(this));
      require(!isWalletLocked_Receive(_to));

      _transfer(msg.sender, _to, _value);

      walletLock(_to, _lockUntilBlock, true, true);
    }
    function _transfer(address _from, address _to, uint256 _value) internal {
        require(_from != address(0));
        require(_to != address(0));

        require(balanceOf[_from] >= _value);
        require(balanceOf[_to].add(_value) > balanceOf[_to]);

        balanceOf[_from] = balanceOf[_from].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        emit Transfer(_from, _to, _value);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
      require(_to != address(this));
      if (!isWalletLocked_Send(msg.sender) && !isWalletLocked_Send(_to)) {
        return super.transfer(_to, _value);
      } else if (lockedWalletInfo[msg.sender].lockUntilBlock > now && lockedWalletInfo[msg.sender].sendLocked == true) {
        emit WalletUnlocked(msg.sender);
        return false;
      } else if (lockedWalletInfo[_to].lockUntilBlock > now && lockedWalletInfo[_to].receiveLocked == true) {
        emit WalletUnlocked(_to);
        return false;
      } else {
        return super.transfer(_to, _value);
      }
    }
    function walletUnlock(address walletAddress) external onlyOwner {
      walletLock(walletAddress, 0, false, false);
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool success) {
        allowance[msg.sender][_spender] = allowance[msg.sender][_spender].add(_addedValue);
        emit Approval(msg.sender, _spender, allowance[msg.sender][_spender]);
        return true;
    }
    function isMyWalletLocked_Receive() public view returns(bool, uint256) {
      return isWalletLocked_Receive(msg.sender);
    }
    function isWalletLocked_Send(address walletAddress) public view returns(bool, uint256) {
      require(walletAddress != address(0));
      WalletLockInfo storage info = lockedWalletInfo[walletAddress];
      if(info.lockUntilBlock > now) {
        return (info.sendLocked, info.lockUntilBlock);
      } else {
        return (false, 0);
      }
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        require(_newOwner != address(0));
        OwnershipTransferred(owner, _newOwner);
        newOwner = _newOwner;
    }
    function isMyWalletLocked_Send() public view returns(bool, uint256) {
      return isWalletLocked_Send(msg.sender);
    }
}

